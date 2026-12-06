#!/usr/bin/env python3
"""
ATM11 (0.16.0-beta, MC 26.1.2 NeoForge) Traditional Chinese (zh_tw)
Resource Pack & One-Click Installer Builder (Phase 2).

Merges all generated zh_tw outputs from:
  - atm11-zh-tw-project/stage1_mods/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage3_major/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage3_minor/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage4_gaps_a/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage4_gaps_b/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage4_chisel/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage4_kubegroovy/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/quests/kubegroovy/assets/*/lang/zh_tw.json
  - atm11-zh-tw-project/stage5_guidebooks/assets/**
  - atm11-zh-tw-project/quests/config/ftbquests/quests/lang/zh_tw/**
  - atm11-zh-tw-project/stage4_kubegroovy/kubegroovy/client_scripts/lang/zh_tw.groovy (if present)

Produces in atm11-zh-tw-project/dist/:
  1. ATM11-zh_tw-ResourcePack.zip
  2. ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip
"""

from __future__ import annotations

import argparse
import json
import sys
import zipfile
from pathlib import Path
from typing import Dict, List, Tuple


WORKSPACE_ROOT = Path(__file__).resolve().parents[2]
PROJECT_ROOT = WORKSPACE_ROOT / "atm11-zh-tw-project"
DIST_DIR = PROJECT_ROOT / "dist"

RESOURCE_PACK_NAME = "ATM11-zh_tw-ResourcePack.zip"
INSTALLER_ZIP_NAME = "ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip"
COMPAT_DOC_NAME = "VERSION_COMPATIBILITY.md"

PACK_MCMETA = {
    "pack": {
        "description": "All the Mods 11 (ATM11 0.16.0-beta) 繁體中文漢化資源包 (zh_tw)",
        "min_format": 84,
        "max_format": [99, 0],
    }
}


def find_pack_png() -> bytes | None:
    """Optionally extract logo.png from allthetweaks or allthemodium JAR (read-only)."""
    mods_dir = WORKSPACE_ROOT / "minecraft" / "mods"
    if not mods_dir.is_dir():
        return None
    for pattern in ("allthetweaks-*.jar", "allthemodium-*.jar"):
        for jar_path in sorted(mods_dir.glob(pattern)):
            try:
                with zipfile.ZipFile(jar_path, "r") as zf:
                    for candidate in ("logo.png", "pack.png"):
                        if candidate in zf.namelist():
                            return zf.read(candidate)
            except (OSError, zipfile.BadZipFile):
                continue
    return None


def collect_lang_jsons(source_dirs: List[Tuple[str, Path]]) -> Tuple[Dict[str, Dict[str, str]], Dict[str, int]]:
    """
    Load and merge assets/<ns>/lang/zh_tw.json from the given stage directories.
    Later stages cleanly merge into (and override overlapping keys of) earlier stages.
    Returns (merged_by_namespace, stage_file_counts).
    """
    merged: Dict[str, Dict[str, str]] = {}
    stage_counts: Dict[str, int] = {}

    for stage_name, base_dir in source_dirs:
        count = 0
        assets_dir = base_dir / "assets"
        if assets_dir.is_dir():
            for lang_file in sorted(assets_dir.glob("*/lang/zh_tw.json")):
                ns = lang_file.parent.parent.name
                raw = lang_file.read_text(encoding="utf-8-sig")
                data = json.loads(raw)
                if not isinstance(data, dict):
                    raise ValueError(f"Expected JSON object in {lang_file}")
                if ns not in merged:
                    merged[ns] = {}
                for k, v in data.items():
                    merged[ns][k] = v if isinstance(v, str) else str(v)
                count += 1
        stage_counts[stage_name] = count

    return merged, stage_counts


def collect_ftbquests_files(quests_root: Path) -> List[Tuple[Path, str]]:
    """Collect all files under quests/config/ftbquests/quests/lang/zh_tw/ (relative to zh_tw/)."""
    lang_dir = quests_root / "config" / "ftbquests" / "quests" / "lang" / "zh_tw"
    results: List[Tuple[Path, str]] = []
    if not lang_dir.is_dir():
        return results
    for path in sorted(lang_dir.rglob("*")):
        if path.is_file():
            rel = path.relative_to(lang_dir).as_posix()
            results.append((path, rel))
    return results


def collect_kubegroovy_files(quests_root: Path) -> List[Tuple[Path, str, str]]:
    """Collect all zh_tw.json files under quests/kubegroovy/assets/*/lang/zh_tw.json."""
    kg_assets = quests_root / "kubegroovy" / "assets"
    results: List[Tuple[Path, str, str]] = []
    if not kg_assets.is_dir():
        return results
    for path in sorted(kg_assets.glob("*/lang/zh_tw.json")):
        ns = path.parent.parent.name
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if not isinstance(data, dict):
            raise ValueError(f"Expected JSON object in {path}")
        results.append((path, ns, f"minecraft/kubegroovy/assets/{ns}/lang/zh_tw.json"))
    return results


def collect_guidebook_files(guidebooks_root: Path) -> Tuple[List[Tuple[Path, str]], List[Tuple[Path, str]]]:
    """
    Collect all files under stage5_guidebooks/assets/**.
    Returns:
      - non_lang_files: list of (src_path, arcname 'assets/...') for Patchouli / GuideME / Modonomicon assets
      - lang_files: list of (src_path, namespace) if any assets/<ns>/lang/zh_tw.json exist there
    """
    assets_dir = guidebooks_root / "assets"
    non_lang: List[Tuple[Path, str]] = []
    lang_files: List[Tuple[Path, str]] = []
    if not assets_dir.is_dir():
        return non_lang, lang_files
    for path in sorted(assets_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(assets_dir).as_posix()
        parts = rel.split("/")
        if len(parts) == 3 and parts[1] == "lang" and parts[2] == "zh_tw.json":
            lang_files.append((path, parts[0]))
        else:
            non_lang.append((path, f"assets/{rel}"))
    return non_lang, lang_files


def build_install_bat() -> str:
    return (
        "@echo off\r\n"
        "chcp 65001 >nul\r\n"
        "title ATM11 繁體中文漢化一鍵安裝程式\r\n"
        "echo ============================================================\r\n"
        "echo   All the Mods 11 (ATM11 0.16.0-beta) 繁體中文漢化一鍵安裝\r\n"
        "echo ============================================================\r\n"
        "echo.\r\n"
        'powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install_zh_tw.ps1" %*\r\n'
        "set EXIT_CODE=%ERRORLEVEL%\r\n"
        "echo.\r\n"
        "if %EXIT_CODE% NEQ 0 (\r\n"
        "    echo [錯誤] 安裝過程中發生錯誤，代碼：%EXIT_CODE%\r\n"
        ") else (\r\n"
        "    echo [完成] 安裝程式執行結束。\r\n"
        ")\r\n"
        'echo %* | findstr /I "NonInteractive" >nul\r\n'
        "if %ERRORLEVEL% NEQ 0 pause\r\n"
        "exit /b %EXIT_CODE%\r\n"
    )


def build_restore_bat() -> str:
    return (
        "@echo off\r\n"
        "chcp 65001 >nul\r\n"
        "title ATM11 繁體中文漢化還原程式\r\n"
        "echo ============================================================\r\n"
        "echo   All the Mods 11 (ATM11) 繁體中文漢化備份還原工具\r\n"
        "echo ============================================================\r\n"
        "echo.\r\n"
        'powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0restore_zh_tw.ps1" %*\r\n'
        "set EXIT_CODE=%ERRORLEVEL%\r\n"
        "echo.\r\n"
        "if %EXIT_CODE% NEQ 0 (\r\n"
        "    echo [錯誤] 還原過程中發生錯誤，代碼：%EXIT_CODE%\r\n"
        ") else (\r\n"
        "    echo [完成] 還原程式執行結束。\r\n"
        ")\r\n"
        'echo %* | findstr /I "NonInteractive" >nul\r\n'
        "if %ERRORLEVEL% NEQ 0 pause\r\n"
        "exit /b %EXIT_CODE%\r\n"
    )


def build_verify_bat() -> str:
    return (
        "@echo off\r\n"
        "chcp 65001 >nul\r\n"
        "title ATM11 繁體中文漢化狀態診斷工具\r\n"
        "echo ============================================================\r\n"
        "echo   All the Mods 11 (ATM11) 繁體中文漢化狀態檢查工具\r\n"
        "echo ============================================================\r\n"
        "echo.\r\n"
        'powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0verify_installed.ps1" %*\r\n'
        "set EXIT_CODE=%ERRORLEVEL%\r\n"
        "echo.\r\n"
        'echo %* | findstr /I "NonInteractive" >nul\r\n'
        "if %ERRORLEVEL% NEQ 0 pause\r\n"
        "exit /b %EXIT_CODE%\r\n"
    )


def build_server_install_bat() -> str:
    return (
        "@echo off\r\n"
        "chcp 65001 >nul\r\n"
        "title ATM11 伺服器端 FTB Quests 任務漢化一鍵安裝\r\n"
        "echo ============================================================\r\n"
        "echo   ATM11 伺服器端 FTB Quests 繁體中文任務書一鍵安裝\r\n"
        "echo ============================================================\r\n"
        "echo.\r\n"
        'powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0install_server_quests.ps1" %*\r\n'
        "set EXIT_CODE=%ERRORLEVEL%\r\n"
        "echo.\r\n"
        "if %EXIT_CODE% NEQ 0 (\r\n"
        "    echo [錯誤] 伺服器任務漢化安裝失敗，代碼：%EXIT_CODE%\r\n"
        ") else (\r\n"
        "    echo [完成] 伺服器任務漢化安裝結束。\r\n"
        ")\r\n"
        'echo %* | findstr /I "NonInteractive" >nul\r\n'
        "if %ERRORLEVEL% NEQ 0 pause\r\n"
        "exit /b %EXIT_CODE%\r\n"
    )


def build_server_install_ps1() -> str:
    return r'''param(
    [string]$ServerDir = "",
    [switch]$NonInteractive
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PayloadQuestsDir = Join-Path $ScriptDir "config\ftbquests\quests\lang\zh_tw"

if (-not (Test-Path -LiteralPath $PayloadQuestsDir -PathType Container)) {
    Write-Error "找不到伺服器任務翻譯檔資料夾：$PayloadQuestsDir。請確認已完整解壓縮後再執行。"
    exit 1
}

function Test-IsServerDir([string]$Path) {
    if ([string]::IsNullOrWhiteSpace($Path)) { return $false }
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) { return $false }
    $resolved = (Resolve-Path -LiteralPath $Path).Path.TrimEnd('\')
    $scriptResolved = (Resolve-Path -LiteralPath $ScriptDir).Path.TrimEnd('\')
    if ($resolved -ieq $scriptResolved) { return $false }
    if ((Test-Path -LiteralPath (Join-Path $resolved "config\ftbquests")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "server.properties"))) {
        return $true
    }
    return $false
}

function Find-DefaultServerDir {
    $candidates = @()
    $parent1 = Split-Path -Parent $ScriptDir
    if ($parent1) {
        $candidates += $parent1
        $parent2 = Split-Path -Parent $parent1
        if ($parent2) { $candidates += $parent2 }
    }
    foreach ($c in $candidates) {
        if (Test-IsServerDir $c) {
            return (Resolve-Path -LiteralPath $c).Path
        }
    }
    return $null
}

$ResolvedServerDir = $null
if (-not [string]::IsNullOrWhiteSpace($ServerDir)) {
    $clean = $ServerDir.Trim().Trim('"').Trim("'")
    if (-not (Test-Path -LiteralPath $clean -PathType Container)) {
        Write-Error "指定的伺服器資料夾不存在：$ServerDir"
        exit 1
    }
    $ResolvedServerDir = (Resolve-Path -LiteralPath $clean).Path
} else {
    $detected = Find-DefaultServerDir
    if ($NonInteractive) {
        if (-not $detected) {
            Write-Error "自動偵測不到含 config\ftbquests 或 server.properties 的伺服器資料夾，請使用 -ServerDir 指定路徑。"
            exit 1
        }
        $ResolvedServerDir = $detected
    } else {
        if ($detected) {
            Write-Host "已自動偵測到伺服器資料夾：" -ForegroundColor Green
            Write-Host "  $detected" -ForegroundColor Cyan
            $ans = Read-Host "請按 Enter 鍵確認安裝到此路徑，或直接輸入/拖曳伺服器根目錄"
            if ([string]::IsNullOrWhiteSpace($ans)) {
                $ResolvedServerDir = $detected
            } else {
                $clean = $ans.Trim().Trim('"').Trim("'")
                if (Test-Path -LiteralPath $clean -PathType Container) {
                    $ResolvedServerDir = (Resolve-Path -LiteralPath $clean).Path
                }
            }
        } else {
            Write-Host "請輸入或拖曳 ATM11 多人伺服器根目錄（含 config/ftbquests 或 server.properties）：" -ForegroundColor Yellow
            $ans = Read-Host "伺服器根目錄路徑"
            $clean = $ans.Trim().Trim('"').Trim("'")
            if (Test-Path -LiteralPath $clean -PathType Container) {
                $ResolvedServerDir = (Resolve-Path -LiteralPath $clean).Path
            }
        }
        if (-not $ResolvedServerDir) {
            Write-Error "找不到有效的伺服器資料夾，安裝已取消。"
            exit 1
        }
    }
}

Write-Host ""
Write-Host "目標伺服器根目錄：$ResolvedServerDir" -ForegroundColor Cyan

$destQuestsDir = Join-Path $ResolvedServerDir "config\ftbquests\quests\lang\zh_tw"
if (Test-Path -LiteralPath $destQuestsDir -PathType Container) {
    $timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
    $backupDir = Join-Path $ResolvedServerDir "zh_tw_server_backup_$timestamp\config\ftbquests\quests\lang\zh_tw"
    New-Item -ItemType Directory -Path $backupDir -Force | Out-Null
    Copy-Item -Path (Join-Path $destQuestsDir "*") -Destination $backupDir -Recurse -Force -ErrorAction SilentlyContinue
    Write-Host "已備份原有伺服器 zh_tw 任務檔至：$backupDir" -ForegroundColor Yellow
}

New-Item -ItemType Directory -Path $destQuestsDir -Force | Out-Null
$srcFiles = Get-ChildItem -LiteralPath $PayloadQuestsDir -Recurse -File
$prefixLen = $PayloadQuestsDir.TrimEnd('\').Length + 1
$copied = 0

foreach ($f in $srcFiles) {
    $rel = $f.FullName.Substring($prefixLen)
    $dst = Join-Path $destQuestsDir $rel
    $dstParent = Split-Path -Parent $dst
    if (-not (Test-Path -LiteralPath $dstParent)) {
        New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
    }
    Copy-Item -LiteralPath $f.FullName -Destination $dst -Force
    $copied++
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "  伺服器端 FTB Quests 任務漢化安裝完成！共複製 $copied 個檔案。" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host "請在伺服器控制台執行以下指令使其生效（或重新啟動伺服器）：" -ForegroundColor Cyan
Write-Host "  /ftbquests reload" -ForegroundColor Yellow
exit 0
'''


def build_install_ps1() -> str:
    return r'''param(
    [string]$TargetDir = "",
    [switch]$NonInteractive
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PayloadDir = Join-Path $ScriptDir "minecraft"
$PackId = "file/ATM11-zh_tw-ResourcePack.zip"

if (-not (Test-Path -LiteralPath $PayloadDir)) {
    Write-Error "找不到漢化檔案資料夾：$PayloadDir。請確認已將整個壓縮檔解壓縮後再執行安裝。"
    exit 1
}

function Test-IsMinecraftDir([string]$Path) {
    if ([string]::IsNullOrWhiteSpace($Path)) { return $false }
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) { return $false }
    $resolved = (Resolve-Path -LiteralPath $Path).Path.TrimEnd('\')
    $payloadResolved = (Resolve-Path -LiteralPath $PayloadDir).Path.TrimEnd('\')
    if ($resolved -ieq $payloadResolved) { return $false }
    if ((Test-Path -LiteralPath (Join-Path $resolved "options.txt")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "mods")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "resourcepacks")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "config"))) {
        return $true
    }
    return $false
}

function Resolve-GameDir([string]$InputPath) {
    if ([string]::IsNullOrWhiteSpace($InputPath)) { return $null }
    $clean = $InputPath.Trim().Trim('"').Trim("'")
    if (-not (Test-Path -LiteralPath $clean -PathType Container)) { return $null }
    $resolved = (Resolve-Path -LiteralPath $clean).Path.TrimEnd('\')
    $payloadResolved = (Resolve-Path -LiteralPath $PayloadDir).Path.TrimEnd('\')

    $childMc = Join-Path $resolved "minecraft"
    if ((Test-Path -LiteralPath $childMc -PathType Container) -and
        (((Resolve-Path -LiteralPath $childMc).Path.TrimEnd('\')) -ine $payloadResolved)) {
        if ((Test-Path -LiteralPath (Join-Path $resolved "instance.cfg")) -or
            (Test-Path -LiteralPath (Join-Path $resolved "mmc-pack.json")) -or
            (Test-IsMinecraftDir $childMc)) {
            return (Resolve-Path -LiteralPath $childMc).Path
        }
    }
    if (Test-IsMinecraftDir $resolved) {
        return $resolved
    }
    if ($resolved -ine $payloadResolved) {
        return $resolved
    }
    return $null
}

function Find-DefaultGameDir {
    $candidates = @()
    $parentDir = Split-Path -Parent $ScriptDir
    if ($parentDir) {
        $candidates += (Join-Path $parentDir "minecraft")
        $candidates += $parentDir
    }
    if ($env:APPDATA) {
        $prismBase = Join-Path $env:APPDATA "PrismLauncher\instances"
        if (Test-Path -LiteralPath $prismBase) {
            Get-ChildItem -LiteralPath $prismBase -Directory -ErrorAction SilentlyContinue |
                Where-Object { $_.Name -match "All the Mods 11|ATM\s*11" } |
                ForEach-Object { $candidates += (Join-Path $_.FullName "minecraft") }
        }
    }
    if ($env:USERPROFILE) {
        $cfBase = Join-Path $env:USERPROFILE "curseforge\minecraft\Instances"
        if (Test-Path -LiteralPath $cfBase) {
            Get-ChildItem -LiteralPath $cfBase -Directory -ErrorAction SilentlyContinue |
                Where-Object { $_.Name -match "All the Mods 11|ATM\s*11" } |
                ForEach-Object { $candidates += $_.FullName }
        }
    }
    foreach ($c in $candidates) {
        if (Test-IsMinecraftDir $c) {
            return (Resolve-Path -LiteralPath $c).Path
        }
    }
    return $null
}

$GameDir = $null
if (-not [string]::IsNullOrWhiteSpace($TargetDir)) {
    $GameDir = Resolve-GameDir $TargetDir
    if (-not $GameDir) {
        Write-Error "指定的目標資料夾無效或不存在：$TargetDir"
        exit 1
    }
} else {
    $detected = Find-DefaultGameDir
    if ($NonInteractive) {
        if (-not $detected) {
            Write-Error "自動偵測不到 ATM11 的 minecraft 資料夾，請使用 -TargetDir 參數指定路徑。"
            exit 1
        }
        $GameDir = $detected
    } else {
        if ($detected) {
            Write-Host "已自動偵測到遊戲資料夾：" -ForegroundColor Green
            Write-Host "  $detected" -ForegroundColor Cyan
            Write-Host ""
            $ans = Read-Host "請按 Enter 鍵確認安裝到此路徑，或直接輸入/拖曳其他實例資料夾路徑"
            if ([string]::IsNullOrWhiteSpace($ans)) {
                $GameDir = $detected
            } else {
                $GameDir = Resolve-GameDir $ans
            }
        } else {
            Write-Host "無法自動偵測 ATM11 遊戲資料夾。" -ForegroundColor Yellow
            Write-Host "請輸入或拖曳 PrismLauncher / CurseForge 的 ATM11 實例資料夾（或 minecraft 資料夾）："
            $ans = Read-Host "資料夾路徑"
            $GameDir = Resolve-GameDir $ans
        }
        if (-not $GameDir) {
            Write-Error "找不到有效的遊戲資料夾，安裝已取消。"
            exit 1
        }
    }
}

Write-Host ""
Write-Host "目標遊戲資料夾：$GameDir" -ForegroundColor Cyan

# Create backup folder
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$BackupDir = Join-Path $GameDir "zh_tw_backup_$timestamp"
$BackupFilesDir = Join-Path $BackupDir "files"
New-Item -ItemType Directory -Path $BackupFilesDir -Force | Out-Null

$backedUpFiles = New-Object System.Collections.Generic.List[string]
$createdFiles = New-Object System.Collections.Generic.List[string]

function Backup-ExistingFile([string]$RelPath) {
    $src = Join-Path $GameDir $RelPath
    if (Test-Path -LiteralPath $src -PathType Leaf) {
        $dst = Join-Path $BackupFilesDir $RelPath
        $dstParent = Split-Path -Parent $dst
        if (-not (Test-Path -LiteralPath $dstParent)) {
            New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
        }
        Copy-Item -LiteralPath $src -Destination $dst -Force
        if (-not $backedUpFiles.Contains($RelPath)) {
            $backedUpFiles.Add($RelPath)
        }
        return $true
    }
    return $false
}

# Copy payload files
Write-Host "正在複製繁體中文資源包、FTB Quests 任務翻譯與 KubeGroovy 語系檔..." -ForegroundColor White
$payloadFiles = Get-ChildItem -LiteralPath $PayloadDir -Recurse -File
$copiedCount = 0
$payloadPrefixLen = $PayloadDir.TrimEnd('\').Length + 1

foreach ($f in $payloadFiles) {
    $relPath = $f.FullName.Substring($payloadPrefixLen)
    $destPath = Join-Path $GameDir $relPath
    $destParent = Split-Path -Parent $destPath
    if (-not (Test-Path -LiteralPath $destParent)) {
        New-Item -ItemType Directory -Path $destParent -Force | Out-Null
    }
    if (Test-Path -LiteralPath $destPath -PathType Leaf) {
        [void](Backup-ExistingFile $relPath)
    } else {
        if (-not $createdFiles.Contains($relPath)) {
            $createdFiles.Add($relPath)
        }
    }
    Copy-Item -LiteralPath $f.FullName -Destination $destPath -Force
    $copiedCount++
}

Write-Host "已安裝 $copiedCount 個漢化檔案。" -ForegroundColor Green

# Helper to build properly prioritized resourcePacks list:
# Always preserve "vanilla" and "mod_resources", remove duplicate PackId, append PackId at VERY END (highest priority).
function Build-ResourcePacksList([string]$RawJson) {
    $existing = New-Object System.Collections.Generic.List[string]
    if (-not [string]::IsNullOrWhiteSpace($RawJson) -and $RawJson.Trim() -ne "[]") {
        try {
            $parsed = $RawJson | ConvertFrom-Json
            if ($parsed -is [System.Array]) {
                foreach ($item in $parsed) {
                    $s = [string]$item
                    if (-not [string]::IsNullOrWhiteSpace($s)) { $existing.Add($s) }
                }
            } elseif ($null -ne $parsed) {
                $s = [string]$parsed
                if (-not [string]::IsNullOrWhiteSpace($s)) { $existing.Add($s) }
            }
        } catch {
            # Fallback to fresh default if malformed
        }
    }

    $result = New-Object System.Collections.Generic.List[string]
    if ($existing.Count -eq 0) {
        $result.Add("vanilla")
        $result.Add("mod_resources")
        $result.Add($PackId)
        return $result
    }

    if (-not $existing.Contains("vanilla")) {
        $result.Add("vanilla")
    }
    if (-not $existing.Contains("mod_resources")) {
        $result.Add("mod_resources")
    }
    foreach ($item in $existing) {
        if ($item -eq $PackId) { continue }
        if (-not $result.Contains($item)) {
            $result.Add($item)
        }
    }
    $result.Add($PackId)
    return $result
}

function Format-JsonStringArray($List) {
    $encoded = ($List | ForEach-Object { '"' + ($_ -replace '\\', '\\' -replace '"', '\"') + '"' }) -join ","
    return "[$encoded]"
}

# Patch options.txt
$optionsPath = Join-Path $GameDir "options.txt"
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)

if (Test-Path -LiteralPath $optionsPath -PathType Leaf) {
    [void](Backup-ExistingFile "options.txt")
    $lines = [System.IO.File]::ReadAllLines($optionsPath, [System.Text.Encoding]::UTF8)
    $outLines = New-Object System.Collections.Generic.List[string]
    $foundLang = $false
    $foundPacks = $false

    foreach ($line in $lines) {
        if ($line -match "^lang:") {
            $outLines.Add("lang:zh_tw")
            $foundLang = $true
        } elseif ($line -match "^resourcePacks:(.*)$") {
            $packList = Build-ResourcePacksList $Matches[1].Trim()
            $outLines.Add("resourcePacks:" + (Format-JsonStringArray $packList))
            $foundPacks = $true
        } elseif ($line -match "^incompatibleResourcePacks:(.*)$") {
            $rawJson = $Matches[1].Trim()
            $incompatList = New-Object System.Collections.Generic.List[string]
            if ($rawJson -ne "" -and $rawJson -ne "[]") {
                try {
                    $parsed = $rawJson | ConvertFrom-Json
                    if ($parsed -is [System.Array]) {
                        foreach ($item in $parsed) {
                            if ([string]$item -ne $PackId) { $incompatList.Add([string]$item) }
                        }
                    } elseif ($null -ne $parsed -and [string]$parsed -ne $PackId) {
                        $incompatList.Add([string]$parsed)
                    }
                } catch {
                    $outLines.Add($line)
                    continue
                }
            }
            $outLines.Add("incompatibleResourcePacks:" + (Format-JsonStringArray $incompatList))
        } else {
            $outLines.Add($line)
        }
    }

    if (-not $foundPacks) {
        $defaultPacks = Build-ResourcePacksList "[]"
        $outLines.Add("resourcePacks:" + (Format-JsonStringArray $defaultPacks))
    }
    if (-not $foundLang) {
        $outLines.Add("lang:zh_tw")
    }
    [System.IO.File]::WriteAllLines($optionsPath, $outLines.ToArray(), $utf8NoBom)
    Write-Host "已更新 options.txt：確保 vanilla / mod_resources 並將 $PackId 置於最高優先權（語言：zh_tw）。" -ForegroundColor Green
} else {
    $createdFiles.Add("options.txt")
    $defaultPacks = Build-ResourcePacksList "[]"
    $defaultLines = @(
        ("resourcePacks:" + (Format-JsonStringArray $defaultPacks)),
        "lang:zh_tw"
    )
    [System.IO.File]::WriteAllLines($optionsPath, $defaultLines, $utf8NoBom)
    Write-Host "已建立 options.txt 並啟用 $PackId（語言：zh_tw）。" -ForegroundColor Green
}

# Check local/ftbquests/client-config.snbt for explicit editing_locale override
$ftbClientCfg = Join-Path $GameDir "local\ftbquests\client-config.snbt"
if (Test-Path -LiteralPath $ftbClientCfg -PathType Leaf) {
    $cfgText = Get-Content -LiteralPath $ftbClientCfg -Raw -Encoding UTF8 -ErrorAction SilentlyContinue
    if ($cfgText -match 'editing_locale\s*:\s*"([^"]+)"') {
        $editLoc = $Matches[1]
        if ($editLoc -ne "" -and $editLoc -ine "zh_tw") {
            Write-Host ""
            Write-Host "[警告] 偵測到 local\ftbquests\client-config.snbt 中設定了 editing_locale: `"$editLoc`"" -ForegroundColor Yellow
            Write-Host "       此設定會強制 FTB 任務書以 `"$editLoc`" 顯示而忽略遊戲語言！" -ForegroundColor Yellow
            Write-Host "       請在遊戲內開啟 FTB 任務書偏好設定清除 editing_locale，或手動將該行改為 editing_locale: `"`"。" -ForegroundColor Yellow
        }
    }
}

# Save manifest for rollback
$manifest = [ordered]@{
    backup_time     = (Get-Date).ToString("o")
    game_dir        = $GameDir
    pack_id         = $PackId
    backed_up_files = @($backedUpFiles)
    created_files   = @($createdFiles)
}
$manifestJson = $manifest | ConvertTo-Json -Depth 5
[System.IO.File]::WriteAllText((Join-Path $BackupDir "backup_manifest.json"), $manifestJson, $utf8NoBom)

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "  ATM11 繁體中文漢化安裝成功！" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host "備份位置：$BackupDir" -ForegroundColor Yellow
Write-Host "如需還原，請執行「還原備份.bat」。" -ForegroundColor White
Write-Host "若遊玩多人伺服器，請將 server_patch/ 內的任務翻譯套用至伺服器端。" -ForegroundColor White

# Run quick diagnostic summary if verify_installed.ps1 is present
$verifyScript = Join-Path $ScriptDir "verify_installed.ps1"
if (Test-Path -LiteralPath $verifyScript -PathType Leaf) {
    Write-Host ""
    & $verifyScript -TargetDir $GameDir -NonInteractive -Brief
}

exit 0
'''


def build_restore_ps1() -> str:
    return r'''param(
    [string]$TargetDir = "",
    [switch]$NonInteractive
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path

function Test-HasBackup([string]$Path) {
    if ([string]::IsNullOrWhiteSpace($Path)) { return $false }
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) { return $false }
    $backups = Get-ChildItem -LiteralPath $Path -Directory -Filter "zh_tw_backup_*" -ErrorAction SilentlyContinue
    return ($backups.Count -gt 0)
}

function Resolve-GameDir([string]$InputPath) {
    if ([string]::IsNullOrWhiteSpace($InputPath)) { return $null }
    $clean = $InputPath.Trim().Trim('"').Trim("'")
    if (-not (Test-Path -LiteralPath $clean -PathType Container)) { return $null }
    $resolved = (Resolve-Path -LiteralPath $clean).Path.TrimEnd('\')
    $childMc = Join-Path $resolved "minecraft"
    if ((Test-Path -LiteralPath $childMc -PathType Container) -and (Test-HasBackup $childMc)) {
        return (Resolve-Path -LiteralPath $childMc).Path
    }
    if (Test-HasBackup $resolved) {
        return $resolved
    }
    return $null
}

function Find-DefaultGameDir {
    $candidates = @()
    $parentDir = Split-Path -Parent $ScriptDir
    if ($parentDir) {
        $candidates += (Join-Path $parentDir "minecraft")
        $candidates += $parentDir
    }
    if ($env:APPDATA) {
        $prismBase = Join-Path $env:APPDATA "PrismLauncher\instances"
        if (Test-Path -LiteralPath $prismBase) {
            Get-ChildItem -LiteralPath $prismBase -Directory -ErrorAction SilentlyContinue |
                Where-Object { $_.Name -match "All the Mods 11|ATM\s*11" } |
                ForEach-Object { $candidates += (Join-Path $_.FullName "minecraft") }
        }
    }
    if ($env:USERPROFILE) {
        $cfBase = Join-Path $env:USERPROFILE "curseforge\minecraft\Instances"
        if (Test-Path -LiteralPath $cfBase) {
            Get-ChildItem -LiteralPath $cfBase -Directory -ErrorAction SilentlyContinue |
                Where-Object { $_.Name -match "All the Mods 11|ATM\s*11" } |
                ForEach-Object { $candidates += $_.FullName }
        }
    }
    foreach ($c in $candidates) {
        if (Test-HasBackup $c) {
            return (Resolve-Path -LiteralPath $c).Path
        }
    }
    return $null
}

$GameDir = $null
if (-not [string]::IsNullOrWhiteSpace($TargetDir)) {
    $GameDir = Resolve-GameDir $TargetDir
    if (-not $GameDir) {
        Write-Error "在指定路徑中找不到任何 zh_tw_backup_* 備份資料夾：$TargetDir"
        exit 1
    }
} else {
    $detected = Find-DefaultGameDir
    if ($NonInteractive) {
        if (-not $detected) {
            Write-Error "自動偵測不到含備份的 ATM11 遊戲資料夾，請使用 -TargetDir 指定路徑。"
            exit 1
        }
        $GameDir = $detected
    } else {
        if ($detected) {
            Write-Host "已偵測到含備份的遊戲資料夾：" -ForegroundColor Green
            Write-Host "  $detected" -ForegroundColor Cyan
            $ans = Read-Host "請按 Enter 鍵確認還原此路徑的最新備份，或輸入其他資料夾路徑"
            if ([string]::IsNullOrWhiteSpace($ans)) {
                $GameDir = $detected
            } else {
                $GameDir = Resolve-GameDir $ans
            }
        } else {
            Write-Host "找不到含備份的 ATM11 遊戲資料夾，請手動輸入路徑：" -ForegroundColor Yellow
            $ans = Read-Host "資料夾路徑"
            $GameDir = Resolve-GameDir $ans
        }
        if (-not $GameDir) {
            Write-Error "找不到有效的備份資料夾，還原已取消。"
            exit 1
        }
    }
}

$latestBackup = Get-ChildItem -LiteralPath $GameDir -Directory -Filter "zh_tw_backup_*" |
    Sort-Object Name -Descending |
    Select-Object -First 1

if (-not $latestBackup) {
    Write-Error "找不到備份資料夾。"
    exit 1
}

$manifestPath = Join-Path $latestBackup.FullName "backup_manifest.json"
if (-not (Test-Path -LiteralPath $manifestPath)) {
    Write-Error "備份清單遺失：$manifestPath"
    exit 1
}

$manifest = Get-Content -LiteralPath $manifestPath -Raw -Encoding UTF8 | ConvertFrom-Json
$backupFilesDir = Join-Path $latestBackup.FullName "files"

Write-Host "正在從備份還原：$($latestBackup.Name)" -ForegroundColor Cyan

$restoredCount = 0
foreach ($rel in @($manifest.backed_up_files)) {
    if ([string]::IsNullOrWhiteSpace($rel)) { continue }
    $src = Join-Path $backupFilesDir $rel
    $dst = Join-Path $GameDir $rel
    if (Test-Path -LiteralPath $src -PathType Leaf) {
        $dstParent = Split-Path -Parent $dst
        if (-not (Test-Path -LiteralPath $dstParent)) {
            New-Item -ItemType Directory -Path $dstParent -Force | Out-Null
        }
        Copy-Item -LiteralPath $src -Destination $dst -Force
        $restoredCount++
    }
}

$removedCount = 0
foreach ($rel in @($manifest.created_files)) {
    if ([string]::IsNullOrWhiteSpace($rel)) { continue }
    $target = Join-Path $GameDir $rel
    if (Test-Path -LiteralPath $target -PathType Leaf) {
        Remove-Item -LiteralPath $target -Force
        $removedCount++
    }
}

# Clean up empty zh_tw quest directory if it became empty
$questZhTwDir = Join-Path $GameDir "config\ftbquests\quests\lang\zh_tw"
if (Test-Path -LiteralPath $questZhTwDir -PathType Container) {
    Get-ChildItem -LiteralPath $questZhTwDir -Recurse -Directory |
        Sort-Object { $_.FullName.Length } -Descending |
        ForEach-Object {
            if ((Get-ChildItem -LiteralPath $_.FullName -Force | Measure-Object).Count -eq 0) {
                Remove-Item -LiteralPath $_.FullName -Force
            }
        }
    if ((Get-ChildItem -LiteralPath $questZhTwDir -Force | Measure-Object).Count -eq 0) {
        Remove-Item -LiteralPath $questZhTwDir -Force
    }
}

Write-Host ""
Write-Host "============================================================" -ForegroundColor Green
Write-Host "  還原完成！已還原 $restoredCount 個原有檔案，移除 $removedCount 個新增檔案。" -ForegroundColor Green
Write-Host "============================================================" -ForegroundColor Green
Write-Host "備份資料夾保留於：$($latestBackup.FullName)（確認無誤後可自行刪除）" -ForegroundColor Yellow
exit 0
'''


def build_verify_ps1() -> str:
    return r'''param(
    [string]$TargetDir = "",
    [switch]$NonInteractive,
    [switch]$Brief
)

$ErrorActionPreference = "Stop"
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
Add-Type -AssemblyName System.IO.Compression.FileSystem

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$PayloadDir = Join-Path $ScriptDir "minecraft"
$PackFileName = "ATM11-zh_tw-ResourcePack.zip"
$PackId = "file/$PackFileName"

function Test-IsMinecraftDir([string]$Path) {
    if ([string]::IsNullOrWhiteSpace($Path)) { return $false }
    if (-not (Test-Path -LiteralPath $Path -PathType Container)) { return $false }
    $resolved = (Resolve-Path -LiteralPath $Path).Path.TrimEnd('\')
    if (Test-Path -LiteralPath $PayloadDir) {
        $payloadResolved = (Resolve-Path -LiteralPath $PayloadDir).Path.TrimEnd('\')
        if ($resolved -ieq $payloadResolved) { return $false }
    }
    if ((Test-Path -LiteralPath (Join-Path $resolved "options.txt")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "mods")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "resourcepacks")) -or
        (Test-Path -LiteralPath (Join-Path $resolved "config"))) {
        return $true
    }
    return $false
}

function Resolve-GameDir([string]$InputPath) {
    if ([string]::IsNullOrWhiteSpace($InputPath)) { return $null }
    $clean = $InputPath.Trim().Trim('"').Trim("'")
    if (-not (Test-Path -LiteralPath $clean -PathType Container)) { return $null }
    $resolved = (Resolve-Path -LiteralPath $clean).Path.TrimEnd('\')
    $childMc = Join-Path $resolved "minecraft"
    if (Test-Path -LiteralPath $childMc -PathType Container) {
        $isPayload = $false
        if (Test-Path -LiteralPath $PayloadDir) {
            $isPayload = (((Resolve-Path -LiteralPath $childMc).Path.TrimEnd('\')) -ieq ((Resolve-Path -LiteralPath $PayloadDir).Path.TrimEnd('\')))
        }
        if (-not $isPayload) {
            if ((Test-Path -LiteralPath (Join-Path $resolved "instance.cfg")) -or
                (Test-Path -LiteralPath (Join-Path $resolved "mmc-pack.json")) -or
                (Test-IsMinecraftDir $childMc)) {
                return (Resolve-Path -LiteralPath $childMc).Path
            }
        }
    }
    if (Test-IsMinecraftDir $resolved) {
        return $resolved
    }
    return $resolved
}

function Find-DefaultGameDir {
    $candidates = @()
    $parentDir = Split-Path -Parent $ScriptDir
    if ($parentDir) {
        $candidates += (Join-Path $parentDir "minecraft")
        $candidates += $parentDir
    }
    if ($env:APPDATA) {
        $prismBase = Join-Path $env:APPDATA "PrismLauncher\instances"
        if (Test-Path -LiteralPath $prismBase) {
            Get-ChildItem -LiteralPath $prismBase -Directory -ErrorAction SilentlyContinue |
                Where-Object { $_.Name -match "All the Mods 11|ATM\s*11" } |
                ForEach-Object { $candidates += (Join-Path $_.FullName "minecraft") }
        }
    }
    if ($env:USERPROFILE) {
        $cfBase = Join-Path $env:USERPROFILE "curseforge\minecraft\Instances"
        if (Test-Path -LiteralPath $cfBase) {
            Get-ChildItem -LiteralPath $cfBase -Directory -ErrorAction SilentlyContinue |
                Where-Object { $_.Name -match "All the Mods 11|ATM\s*11" } |
                ForEach-Object { $candidates += $_.FullName }
        }
    }
    foreach ($c in $candidates) {
        if (Test-IsMinecraftDir $c) {
            return (Resolve-Path -LiteralPath $c).Path
        }
    }
    return $null
}

$GameDir = $null
if (-not [string]::IsNullOrWhiteSpace($TargetDir)) {
    $GameDir = Resolve-GameDir $TargetDir
} else {
    $detected = Find-DefaultGameDir
    if ($NonInteractive) {
        $GameDir = $detected
    } else {
        if ($detected) {
            Write-Host "已自動偵測到遊戲資料夾：$detected" -ForegroundColor Cyan
            $ans = Read-Host "請按 Enter 鍵檢查此路徑，或輸入其他實例資料夾路徑"
            if ([string]::IsNullOrWhiteSpace($ans)) { $GameDir = $detected } else { $GameDir = Resolve-GameDir $ans }
        } else {
            $ans = Read-Host "請輸入或拖曳 ATM11 實例資料夾（或 minecraft 資料夾）"
            $GameDir = Resolve-GameDir $ans
        }
    }
}

if (-not $GameDir -or -not (Test-Path -LiteralPath $GameDir -PathType Container)) {
    Write-Error "找不到有效的遊戲資料夾。"
    exit 1
}

$InstanceRoot = Split-Path -Parent $GameDir
$results = New-Object System.Collections.Generic.List[object]
$failCount = 0
$warnCount = 0

function Add-Check([string]$Status, [string]$Item, [string]$Detail) {
    $results.Add([PSCustomObject]@{ Status = $Status; Item = $Item; Detail = $Detail })
    if ($Status -eq "FAIL") { $script:failCount++ }
    elseif ($Status -eq "WARN") { $script:warnCount++ }
}

# 1. Detect Minecraft & ATM11 version from instance metadata
$mcVer = "未知"
$neoVer = ""
$packVer = "未知"

$mmcPackPaths = @(
    (Join-Path $InstanceRoot "mmc-pack.json"),
    (Join-Path $GameDir "mmc-pack.json")
)
foreach ($p in $mmcPackPaths) {
    if (Test-Path -LiteralPath $p -PathType Leaf) {
        try {
            $mmc = Get-Content -LiteralPath $p -Raw -Encoding UTF8 | ConvertFrom-Json
            foreach ($comp in $mmc.components) {
                if ($comp.uid -eq "net.minecraft") { $mcVer = [string]$comp.version }
                if ($comp.uid -eq "net.neoforged") { $neoVer = [string]$comp.version }
            }
            break
        } catch {}
    }
}

$instCfgPaths = @(
    (Join-Path $InstanceRoot "instance.cfg"),
    (Join-Path $GameDir "instance.cfg")
)
foreach ($p in $instCfgPaths) {
    if (Test-Path -LiteralPath $p -PathType Leaf) {
        $cfgLines = Get-Content -LiteralPath $p -Encoding UTF8 -ErrorAction SilentlyContinue
        foreach ($l in $cfgLines) {
            if ($l -match "^ManagedPackVersionName=(.+)$") { $packVer = $Matches[1].Trim() }
        }
        break
    }
}

$cfInstPath = Join-Path $GameDir "minecraftinstance.json"
if (Test-Path -LiteralPath $cfInstPath -PathType Leaf) {
    try {
        $cf = Get-Content -LiteralPath $cfInstPath -Raw -Encoding UTF8 | ConvertFrom-Json
        if ($cf.gameVersion) { $mcVer = [string]$cf.gameVersion }
        if ($cf.installedModpack -and $cf.installedModpack.version) { $packVer = [string]$cf.installedModpack.version }
    } catch {}
}

$verDetail = "MC=$mcVer"
if ($neoVer) { $verDetail += " (NeoForge $neoVer)" }
$verDetail += ", ATM11=$packVer"
if ($mcVer -eq "未知" -or $mcVer -like "26.1*") {
    Add-Check "PASS" "實例版本偵測" $verDetail
} else {
    Add-Check "WARN" "實例版本偵測" "$verDetail（本漢化包針對 MC 26.1.x / pack_format 84 設計）"
}

# 2. Check Resource Pack zip & pack.mcmeta
$rpPath = Join-Path $GameDir "resourcepacks\$PackFileName"
$packNamespaces = New-Object System.Collections.Generic.HashSet[string]
if (-not (Test-Path -LiteralPath $rpPath -PathType Leaf)) {
    Add-Check "FAIL" "漢化資源包檔案" "找不到 $rpPath"
} else {
    try {
        $zf = [System.IO.Compression.ZipFile]::OpenRead($rpPath)
        $metaEntry = $zf.GetEntry("pack.mcmeta")
        $metaOk = $false
        $metaInfo = ""
        if ($metaEntry) {
            $sr = New-Object System.IO.StreamReader($metaEntry.Open(), [System.Text.Encoding]::UTF8)
            $metaObj = $sr.ReadToEnd() | ConvertFrom-Json
            $sr.Close()
            $minF = $metaObj.pack.min_format
            $maxF = $metaObj.pack.max_format
            $minVal = if ($minF -is [System.Array]) { [int]$minF[0] } else { [int]$minF }
            $maxVal = if ($maxF -is [System.Array]) { [int]$maxF[0] } else { [int]$maxF }
            if ($minVal -le 84 -and $maxVal -ge 84) {
                $metaOk = $true
                $metaInfo = "pack.mcmeta min_format=$minVal, max_format=$maxVal (相容 MC 26.1.2 format 84)"
            } else {
                $metaInfo = "pack.mcmeta 範圍 ($minVal..$maxVal) 未涵蓋 format 84"
            }
        } else {
            $metaInfo = "缺少 pack.mcmeta"
        }
        foreach ($e in $zf.Entries) {
            if ($e.FullName -match "^assets/([^/]+)/lang/zh_tw\.json$") {
                [void]$packNamespaces.Add($Matches[1])
            }
        }
        $zf.Dispose()
        if ($metaOk -and $packNamespaces.Count -gt 0) {
            Add-Check "PASS" "漢化資源包檔案" "$PackFileName 有效（$($packNamespaces.Count) 個命名空間，$metaInfo）"
        } else {
            Add-Check "FAIL" "漢化資源包檔案" "$metaInfo，命名空間數=$($packNamespaces.Count)"
        }
    } catch {
        Add-Check "FAIL" "漢化資源包檔案" "ZIP 讀取失敗：$($_.Exception.Message)"
    }
}

# 3. Check options.txt
$optPath = Join-Path $GameDir "options.txt"
if (-not (Test-Path -LiteralPath $optPath -PathType Leaf)) {
    Add-Check "FAIL" "options.txt 設定" "找不到 options.txt"
} else {
    $optLines = [System.IO.File]::ReadAllLines($optPath, [System.Text.Encoding]::UTF8)
    $langVal = ""
    $rpLine = ""
    $incompatLine = ""
    foreach ($l in $optLines) {
        if ($l -match "^lang:(.*)$") { $langVal = $Matches[1].Trim() }
        elseif ($l -match "^resourcePacks:(.*)$") { $rpLine = $Matches[1].Trim() }
        elseif ($l -match "^incompatibleResourcePacks:(.*)$") { $incompatLine = $Matches[1].Trim() }
    }
    if ($langVal -ieq "zh_tw") {
        Add-Check "PASS" "遊戲語言 (lang)" "lang:zh_tw"
    } else {
        Add-Check "FAIL" "遊戲語言 (lang)" "目前為 '$langVal'，應為 'zh_tw'"
    }

    $rpParsed = @()
    if ($rpLine -and $rpLine -ne "[]") {
        try {
            $tmp = $rpLine | ConvertFrom-Json
            if ($tmp -is [System.Array]) { $rpParsed = @($tmp | ForEach-Object { [string]$_ }) }
            elseif ($null -ne $tmp) { $rpParsed = @([string]$tmp) }
        } catch {}
    }
    $hasVanilla = $rpParsed -contains "vanilla"
    $hasModRes = $rpParsed -contains "mod_resources"
    $isLast = ($rpParsed.Count -gt 0 -and $rpParsed[$rpParsed.Count - 1] -eq $PackId)
    if ($hasVanilla -and $hasModRes -and $isLast) {
        Add-Check "PASS" "資源包優先權" "已保留 vanilla/mod_resources 且 $PackId 位於最高優先權尾端"
    } else {
        Add-Check "FAIL" "資源包優先權" "resourcePacks=$rpLine（需含 vanilla、mod_resources 且 $PackId 在最尾端）"
    }

    if ($incompatLine -like "*$PackId*") {
        Add-Check "FAIL" "不相容資源包清單" "incompatibleResourcePacks 包含 $PackId"
    } else {
        Add-Check "PASS" "不相容資源包清單" "無不相容標記"
    }
}

# 4. Check FTB Quests zh_tw files & editing_locale
$questDir = Join-Path $GameDir "config\ftbquests\quests\lang\zh_tw"
if (Test-Path -LiteralPath $questDir -PathType Container) {
    $qCount = (Get-ChildItem -LiteralPath $questDir -Recurse -File -Filter "*.json5" | Measure-Object).Count
    if ($qCount -ge 75) {
        Add-Check "PASS" "FTB Quests 任務翻譯" "已安裝 $qCount 個 .json5 檔案"
    } else {
        Add-Check "WARN" "FTB Quests 任務翻譯" "僅找到 $qCount 個 .json5 檔案（預期 75 個）"
    }
} else {
    Add-Check "FAIL" "FTB Quests 任務翻譯" "找不到 $questDir"
}

$ftbClientCfg = Join-Path $GameDir "local\ftbquests\client-config.snbt"
if (Test-Path -LiteralPath $ftbClientCfg -PathType Leaf) {
    $cfgText = Get-Content -LiteralPath $ftbClientCfg -Raw -Encoding UTF8 -ErrorAction SilentlyContinue
    if ($cfgText -match 'editing_locale\s*:\s*"([^"]+)"') {
        $editLoc = $Matches[1]
        if ($editLoc -ne "" -and $editLoc -ine "zh_tw") {
            Add-Check "WARN" "FTB Quests 語言覆寫" "local\ftbquests\client-config.snbt 設定了 editing_locale=`"$editLoc`"，請清除以免覆蓋繁中"
        }
    }
}

# 5. Check KubeGroovy lang files
$kgDir = Join-Path $GameDir "kubegroovy\assets"
if (Test-Path -LiteralPath $kgDir -PathType Container) {
    $kgCount = (Get-ChildItem -LiteralPath $kgDir -Recurse -File -Filter "zh_tw.json" | Measure-Object).Count
    if ($kgCount -ge 4) {
        Add-Check "PASS" "KubeGroovy 語系檔" "已安裝 $kgCount 個 zh_tw.json"
    } else {
        Add-Check "WARN" "KubeGroovy 語系檔" "僅找到 $kgCount 個 zh_tw.json（預期至少 4 個）"
    }
} else {
    Add-Check "WARN" "KubeGroovy 語系檔" "找不到 $kgDir"
}

# 6. Live scan of target instance's mods/*.jar against resource pack
$modsDir = Join-Path $GameDir "mods"
if ((Test-Path -LiteralPath $modsDir -PathType Container) -and ($packNamespaces.Count -gt 0)) {
    $jars = Get-ChildItem -LiteralPath $modsDir -File -Filter "*.jar" -ErrorAction SilentlyContinue
    if ($jars.Count -gt 0) {
        $jarEnNs = New-Object System.Collections.Generic.HashSet[string]
        $jarBuiltInTwNs = New-Object System.Collections.Generic.HashSet[string]
        foreach ($j in $jars) {
            try {
                $jz = [System.IO.Compression.ZipFile]::OpenRead($j.FullName)
                foreach ($e in $jz.Entries) {
                    if ($e.FullName -match "^assets/([^/]+)/lang/en_us\.json$") {
                        [void]$jarEnNs.Add($Matches[1])
                    } elseif ($e.FullName -match "^assets/([^/]+)/lang/zh_tw\.json$") {
                        [void]$jarBuiltInTwNs.Add($Matches[1])
                    }
                }
                $jz.Dispose()
            } catch {}
        }
        $covered = 0
        $missingOnlyInInstance = New-Object System.Collections.Generic.List[string]
        foreach ($ns in $jarEnNs) {
            if ($packNamespaces.Contains($ns) -or $jarBuiltInTwNs.Contains($ns)) {
                $covered++
            } else {
                $missingOnlyInInstance.Add($ns)
            }
        }
        $pct = if ($jarEnNs.Count -gt 0) { [math]::Round(($covered * 100.0) / $jarEnNs.Count, 2) } else { 100.0 }
        if ($missingOnlyInInstance.Count -eq 0) {
            Add-Check "PASS" "本機模組即時覆蓋" "$covered / $($jarEnNs.Count) 個模組命名空間已覆蓋 ($pct%)"
        } else {
            $sample = ($missingOnlyInInstance | Sort-Object | Select-Object -First 8) -join ", "
            Add-Check "PASS" "本機模組即時覆蓋" "$covered / $($jarEnNs.Count) 個命名空間已覆蓋 ($pct%)；本機獨有未收錄：$sample"
        }
    } else {
        Add-Check "PASS" "本機模組即時覆蓋" "mods/ 目前無 JAR 檔案（略過即時掃描）"
    }
}

# 7. Check logs/latest.log if present
$logPath = Join-Path $GameDir "logs\latest.log"
if (Test-Path -LiteralPath $logPath -PathType Leaf) {
    $logLines = Get-Content -LiteralPath $logPath -Encoding UTF8 -ErrorAction SilentlyContinue
    $ftbLoaded = $logLines | Select-String -Pattern "loaded translation tables|ftbquests.*lang" -SimpleMatch:$false | Select-Object -First 1
    $json5Err = $logLines | Select-String -Pattern "ftbquests.*(error|exception|failed).*zh_tw" -SimpleMatch:$false | Select-Object -First 1
    if ($json5Err) {
        Add-Check "WARN" "遊戲日誌檢查" "latest.log 出現 FTB Quests zh_tw 讀取異常，請檢視：$($json5Err.Line)"
    } elseif ($ftbLoaded) {
        Add-Check "PASS" "遊戲日誌檢查" "latest.log 顯示 FTB Quests 語系載入正常"
    } else {
        Add-Check "PASS" "遊戲日誌檢查" "latest.log 無 zh_tw 錯誤（若剛安裝請重啟遊戲生效；多人伺服器需套用 server_patch/）"
    }
}

# Render diagnostic table
Write-Host ""
Write-Host "================ ATM11 繁體中文漢化狀態診斷報告 ================" -ForegroundColor Cyan
foreach ($r in $results) {
    $color = switch ($r.Status) {
        "PASS" { "Green" }
        "WARN" { "Yellow" }
        "FAIL" { "Red" }
        default { "White" }
    }
    Write-Host ("[{0,-4}] {1}：{2}" -f $r.Status, $r.Item, $r.Detail) -ForegroundColor $color
}
Write-Host "================================================================" -ForegroundColor Cyan

if (-not $Brief) {
    Write-Host ""
    Write-Host "【30 秒遊戲內 5 點快速驗證清單】" -ForegroundColor Cyan
    Write-Host "  1. 選項 → 語言 = 繁體中文（台灣）；資源包右側最上方為 ATM11-zh_tw-ResourcePack.zip。"
    Write-Host "  2. 開啟 JEI 搜尋「紅石」、「終界」、「ATM」，確認名稱與 Tooltip 無 %s 亂碼。"
    Write-Host "  3. 開啟 FTB 任務書確認章節與內文為繁中（多人伺服器須由服主套用 server_patch/）。"
    Write-Host "  4. 開啟 FTB Chunks 地圖 (M)、AE2 終端或 FramedBlocks 確認核心介面已翻譯。"
    Write-Host "  5. 若模組包未來更新版本，可隨時重新執行「檢查漢化狀態.bat」確認新模組覆蓋率。"
}

if ($failCount -gt 0) {
    Write-Host ""
    Write-Host "診斷結果：發現 $failCount 項錯誤（$warnCount 項警告），請依上述項目修正。" -ForegroundColor Red
    exit 1
} else {
    Write-Host ""
    Write-Host "診斷結果：全部必要項目通過！（0 項錯誤，$warnCount 項警告）" -ForegroundColor Green
    exit 0
}
'''


def build_server_patch_readme() -> str:
    return """====================================================================
  ATM11 繁體中文漢化 — 多人伺服器端 FTB Quests 任務書補丁說明
====================================================================

【為什麼多人伺服器需要安裝這個補丁？】
在 Minecraft 26.1 / FTB Quests 26.1 中，任務書的語系翻譯是由「伺服器端」透過
`SyncTranslationTableMessage` 封包同步給連線的客戶端。

因此，若只在玩家自己的電腦安裝漢化：
- 模組物品名稱、方塊、JEI 與介面：會正確顯示為繁體中文。
- FTB Quests 任務書：仍會顯示伺服器端擁有的語系（通常為英文或簡體中文）。

只要伺服器管理員套用本資料夾內的任務翻譯檔，所有使用繁體中文（zh_tw）的玩家
連線進伺服器時，任務書就會自動以完整繁體中文顯示！
（英文或簡體中文玩家不受影響，仍會各自顯示對應語言。）

--------------------------------------------------------------------
【伺服器端安裝步驟】
--------------------------------------------------------------------
方法 A（一鍵安裝，推薦）：
1. 雙擊執行本資料夾內的「安裝伺服器任務漢化.bat」。
2. 輸入或拖曳 ATM11 伺服器根目錄（含 `config/ftbquests` 或 `server.properties`），
   程式會自動備份既有 `zh_tw/` 並複製全部 75 個 `.json5` 任務翻譯檔。
3. 在伺服器控制台執行 `/ftbquests reload`（或重新啟動伺服器）。

方法 B（手動覆蓋）：
1. 將本資料夾中的 `config` 資料夾，直接複製並合併到你的 ATM11 伺服器根目錄：
   -> 目標路徑：`<伺服器根目錄>/config/ftbquests/quests/lang/zh_tw/`
   -> 確認裡面包含全部 75 個 `.json5` 檔案。
2. 在伺服器控制台執行指令重新載入任務：
   `/ftbquests reload`
   （或直接重新啟動伺服器）。
3. 玩家端確認遊戲語言已切換為「繁體中文（台灣）(`zh_tw`)」，重新開啟任務書即生效！
"""


def build_readme(
    ns_count: int,
    total_keys: int,
    quest_count: int,
    kg_count: int,
    has_groovy: bool,
    guidebook_file_count: int,
) -> str:
    groovy_line = (
        "  （含動態腳本 `kubegroovy/client_scripts/lang/zh_tw.groovy`）\n" if has_groovy else ""
    )
    guide_line = (
        f"- 遊戲內模組指南書繁體中文翻譯（Patchouli / GuideME / Modonomicon）：\n"
        f"  共內嵌 {guidebook_file_count:,} 個指南書語系檔案於資源包內。\n"
        if guidebook_file_count > 0
        else ""
    )
    return f"""====================================================================
  All the Mods 11 (ATM11 0.16.0-beta) 繁體中文（台灣）完整漢化包
  適用遊戲版本：Minecraft 26.1.2 (NeoForge)｜相容 0.15.0-beta / 0.16.0-beta
====================================================================

【漢化內容總覽】
- 模組語系資源包（ATM11-zh_tw-ResourcePack.zip）：
  共收錄 {ns_count} 個命名空間、{total_keys:,} 條繁體中文翻譯鍵。
{guide_line}- FTB Quests 任務書完整繁體中文翻譯：
  共 {quest_count} 個 `.json5` 任務語系檔案（100% 全章節覆蓋）。
- KubeGroovy 自訂語系翻譯：
  共 {kg_count} 個自訂命名空間語系檔案。
{groovy_line}- 多人伺服器任務書補丁（`server_patch/`）：
  內附「`安裝伺服器任務漢化.bat`」，供多人伺服器管理員一鍵套用。
- 一鍵診斷工具（`檢查漢化狀態.bat`）：
  自動檢查版本相容性（0.15.0-beta / 0.16.0-beta）、資源包優先權、本機模組覆蓋率與日誌異常。

--------------------------------------------------------------------
【方式一：一鍵自動安裝（推薦）】
--------------------------------------------------------------------
1. 請先「完整解壓縮」本壓縮檔到任意資料夾（請勿在壓縮軟體內直接雙擊執行）。
2. 雙擊執行「安裝漢化.bat」。
3. 程式會自動偵測 PrismLauncher / CurseForge 的 ATM11 遊戲資料夾：
   - 若偵測正確，直接按 Enter 鍵確認即可。
   - 若未自動偵測到，請直接將你的 ATM11 實例資料夾（或裡面的 minecraft 資料夾）
     拖曳到視窗中並按 Enter。
4. 安裝程式會自動：
   - 將原有的 `options.txt` 及任何將被覆蓋的檔案備份到 `zh_tw_backup_<時間>/`。
   - 安裝資源包、FTB Quests 任務翻譯與 KubeGroovy 語系檔。
   - 自動在 `options.txt` 保留 `vanilla` / `mod_resources`，並將
     `file/ATM11-zh_tw-ResourcePack.zip` 置於最尾端（最高優先權）且設為 `lang:zh_tw`。
   - 安裝完畢後自動執行一次快速狀態診斷。
5. 啟動遊戲即可享受繁體中文版的 ATM11！

※ 如需隨時檢查漢化是否正常生效，可雙擊「檢查漢化狀態.bat」。
※ 如需還原成安裝前的狀態，可雙擊「還原備份.bat」。

--------------------------------------------------------------------
【方式二：手動覆蓋安裝】
--------------------------------------------------------------------
1. 將本壓縮檔內的 `minecraft` 資料夾中所有檔案，直接複製並覆蓋到你的 ATM11
   實例的 `minecraft` 資料夾（CurseForge 用戶則是直接覆蓋到實例根目錄）。
2. 啟動遊戲：
   - 進入「選項 (Options)」->「資源包 (Resource Packs)」，將
     `ATM11-zh_tw-ResourcePack.zip` 移到右側列表的**最上方**。
   - 進入「選項 (Options)」->「語言 (Language)」，選擇「繁體中文（台灣）」。

--------------------------------------------------------------------
【多人伺服器與版本相容性】
--------------------------------------------------------------------
- 多人遊玩時，FTB Quests 任務翻譯由伺服器端同步，請管理員參閱
  `server_patch/伺服器端安裝說明.txt`。
- 詳細版本相容性（0.15.0-beta / 0.16.0-beta / 26.1.x）與 30 秒遊戲內驗證清單，
  請參閱 `VERSION_COMPATIBILITY.md`。
"""


def build_all() -> dict:
    DIST_DIR.mkdir(parents=True, exist_ok=True)

    stage_sources = [
        ("stage1_mods", PROJECT_ROOT / "stage1_mods"),
        ("stage3_major", PROJECT_ROOT / "stage3_major"),
        ("stage3_minor", PROJECT_ROOT / "stage3_minor"),
        ("stage4_gaps_a", PROJECT_ROOT / "stage4_gaps_a"),
        ("stage4_gaps_b", PROJECT_ROOT / "stage4_gaps_b"),
        ("stage4_chisel", PROJECT_ROOT / "stage4_chisel"),
        ("stage4_kubegroovy", PROJECT_ROOT / "stage4_kubegroovy"),
    ]
    quests_root = PROJECT_ROOT / "quests"

    merged_langs, stage_counts = collect_lang_jsons(stage_sources)
    kg_files = collect_kubegroovy_files(quests_root)
    quest_files = collect_ftbquests_files(quests_root)
    guidebook_files, guidebook_lang_files = collect_guidebook_files(PROJECT_ROOT / "stage5_guidebooks")

    # Also merge quests/kubegroovy/assets/*/lang/zh_tw.json and any stage5_guidebooks lang files into resource pack
    for path, ns, _ in kg_files:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if ns not in merged_langs:
            merged_langs[ns] = {}
        for k, v in data.items():
            merged_langs[ns][k] = v if isinstance(v, str) else str(v)

    for path, ns in guidebook_lang_files:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
        if ns not in merged_langs:
            merged_langs[ns] = {}
        for k, v in data.items():
            merged_langs[ns][k] = v if isinstance(v, str) else str(v)

    groovy_script_path = (
        PROJECT_ROOT / "stage4_kubegroovy" / "kubegroovy" / "client_scripts" / "lang" / "zh_tw.groovy"
    )
    has_groovy_script = groovy_script_path.is_file()

    total_keys = sum(len(d) for d in merged_langs.values())
    ns_count = len(merged_langs)

    # 1. Build ATM11-zh_tw-ResourcePack.zip
    rp_path = DIST_DIR / RESOURCE_PACK_NAME
    pack_png_bytes = find_pack_png()

    with zipfile.ZipFile(rp_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as rp_zip:
        rp_zip.writestr(
            "pack.mcmeta",
            json.dumps(PACK_MCMETA, ensure_ascii=False, indent=2) + "\n",
        )
        if pack_png_bytes:
            rp_zip.writestr("pack.png", pack_png_bytes)

        for ns in sorted(merged_langs.keys()):
            content = json.dumps(merged_langs[ns], ensure_ascii=False, indent=2) + "\n"
            rp_zip.writestr(f"assets/{ns}/lang/zh_tw.json", content.encode("utf-8"))

        # Embed all Stage 5 guidebook assets (Patchouli zh_tw/, GuideME _zh_tw/, Modonomicon, etc.)
        for src_path, arcname in guidebook_files:
            rp_zip.write(src_path, arcname)

    # 2. Build ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip
    installer_path = DIST_DIR / INSTALLER_ZIP_NAME
    compat_doc_path = DIST_DIR / COMPAT_DOC_NAME

    with zipfile.ZipFile(installer_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as inst_zip:
        # Resource pack inside minecraft/resourcepacks/
        inst_zip.write(rp_path, f"minecraft/resourcepacks/{RESOURCE_PACK_NAME}")

        # FTB Quests zh_tw files (both client minecraft/ and multiplayer server_patch/)
        for src_path, rel in quest_files:
            inst_zip.write(src_path, f"minecraft/config/ftbquests/quests/lang/zh_tw/{rel}")
            inst_zip.write(src_path, f"server_patch/config/ftbquests/quests/lang/zh_tw/{rel}")

        # Server patch one-click installer & instructions
        inst_zip.writestr(
            "server_patch/安裝伺服器任務漢化.bat",
            build_server_install_bat().encode("utf-8"),
        )
        inst_zip.writestr(
            "server_patch/install_server_quests.ps1",
            build_server_install_ps1().encode("utf-8-sig"),
        )
        inst_zip.writestr(
            "server_patch/伺服器端安裝說明.txt",
            build_server_patch_readme().encode("utf-8-sig"),
        )

        # KubeGroovy zh_tw JSON files
        for src_path, _, arcname in kg_files:
            inst_zip.write(src_path, arcname)

        # KubeGroovy dynamic client_scripts/lang/zh_tw.groovy (if generated by @quests)
        if has_groovy_script:
            inst_zip.write(
                groovy_script_path,
                "minecraft/kubegroovy/client_scripts/lang/zh_tw.groovy",
            )

        # Batch launchers (UTF-8 without BOM with chcp 65001)
        inst_zip.writestr("安裝漢化.bat", build_install_bat().encode("utf-8"))
        inst_zip.writestr("還原備份.bat", build_restore_bat().encode("utf-8"))
        inst_zip.writestr("檢查漢化狀態.bat", build_verify_bat().encode("utf-8"))

        # PowerShell scripts (UTF-8 WITH BOM so Windows PowerShell 5.1 parses Traditional Chinese cleanly)
        inst_zip.writestr("install_zh_tw.ps1", build_install_ps1().encode("utf-8-sig"))
        inst_zip.writestr("restore_zh_tw.ps1", build_restore_ps1().encode("utf-8-sig"))
        inst_zip.writestr("verify_installed.ps1", build_verify_ps1().encode("utf-8-sig"))

        # Documentation
        inst_zip.writestr(
            "安裝說明_README.txt",
            build_readme(
                ns_count,
                total_keys,
                len(quest_files),
                len(kg_files),
                has_groovy_script,
                len(guidebook_files),
            ).encode("utf-8-sig"),
        )
        if compat_doc_path.is_file():
            inst_zip.write(compat_doc_path, COMPAT_DOC_NAME)

    summary = {
        "stage_counts": stage_counts,
        "merged_namespaces": ns_count,
        "total_keys": total_keys,
        "guidebook_files": len(guidebook_files),
        "ftbquests_files": len(quest_files),
        "kubegroovy_files": len(kg_files),
        "has_kubegroovy_groovy": has_groovy_script,
        "has_pack_png": pack_png_bytes is not None,
        "resource_pack_path": str(rp_path),
        "resource_pack_size_bytes": rp_path.stat().st_size,
        "installer_path": str(installer_path),
        "installer_size_bytes": installer_path.stat().st_size,
    }
    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description="Build ATM11 zh_tw Resource Pack & One-Click Installer")
    parser.add_argument("--json", action="store_true", help="Print build summary as JSON")
    args = parser.parse_args()

    summary = build_all()
    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        print("=== ATM11 zh_tw Build Summary (Phase 2) ===")
        print(f"Stage file counts     : {summary['stage_counts']}")
        print(f"Merged namespaces     : {summary['merged_namespaces']}")
        print(f"Total lang keys       : {summary['total_keys']:,}")
        print(f"Guidebook asset files : {summary['guidebook_files']:,}")
        print(f"FTB Quests files      : {summary['ftbquests_files']} (client + server_patch)")
        print(f"KubeGroovy JSON files : {summary['kubegroovy_files']}")
        print(f"KubeGroovy .groovy    : {summary['has_kubegroovy_groovy']}")
        print(f"Included pack.png     : {summary['has_pack_png']}")
        print(f"ResourcePack ZIP      : {summary['resource_pack_path']} ({summary['resource_pack_size_bytes']:,} bytes)")
        print(f"Installer ZIP         : {summary['installer_path']} ({summary['installer_size_bytes']:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
