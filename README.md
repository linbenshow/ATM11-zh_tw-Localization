# All the Mods 11 (ATM-11) 繁體中文（台灣 `zh_tw`）完整漢化專案

適用於 **All the Mods 11 (`0.16.0-beta` / `0.15.0-beta`)** — **Minecraft `26.1.2` (NeoForge)** 的完整台灣繁體中文（`zh_tw`）在地化資源包、FTB Quests 任務書、KubeGroovy 自訂語系與 48 本遊戲內指南書。

👉 **立即下載最新版本**：前往 [**GitHub Releases**](https://github.com/linbenshow/ATM11-zh_tw-Localization/releases/latest) 下載 `ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip`（完整一鍵安裝包）或 `ATM11-zh_tw-ResourcePack.zip`（純資源包）。

---

## 漢化覆蓋率一覽

| 項目 | 覆蓋統計 | 覆蓋率 | 說明 |
| :--- | :---: | :---: | :--- |
| **全模組語系（265 個 JAR 命名空間）** | **128,689 / 128,691 鍵** | **100.00%** | 涵蓋所有核心模組（JEI、AE2、FTB 系列、Allthemodium、Apotheosis、FramedBlocks、Aether II 天境 II、Ars Magica、Stellaris、Witchery 等） |
| **Chisel 鑿子全材質變體** | **38,008 / 38,008 鍵** | **100.00%** | 完整涵蓋所有方塊材質名稱、紋理描述與建築師手冊 |
| **FTB Quests 任務書** | **75 / 75 檔案（9,607 鍵）** | **100.00%** | 全主線與模組章節完整繁中化，附多人伺服器端專用補丁 (`server_patch/`) |
| **遊戲內模組指南書（48 個模組）** | **1,528 個檔案** | **100.00%** | 1,192 份 Patchouli `.json` + 336 份 GuideME `.md`（含 **Auroral 極光之境** 30 頁完整指南）+ 5 個 Modonomicon 模組 |
| **KubeGroovy 自訂語系** | **4 靜態命名空間 + 197 動態鍵** | **100.00%** | 含 `zh_tw.groovy` 動態語系腳本 |
| **自動化 QA 品質檢驗** | **0 語法錯／0 簡體殘留／0 佔位符錯** | **PASS** | 詳見 [`dist/QA_REPORT.md`](dist/QA_REPORT.md) |

---

## 版本相容性

- **`ATM-11 0.16.0-beta`**（MC `26.1.2` / NeoForge `26.1.2.130`）：原生完全相容。
- **`ATM-11 0.15.0-beta`**（MC `26.1.2` / NeoForge `26.1.2.126`）：完全相容，零警告／零錯誤。
- 詳細相容性與 30 秒遊戲內驗證清單請參閱 [`dist/VERSION_COMPATIBILITY.md`](dist/VERSION_COMPATIBILITY.md)。

---

## 安裝方式

### 1. 玩家端：一鍵自動安裝（推薦）

1. 從 [**Releases**](https://github.com/linbenshow/ATM11-zh_tw-Localization/releases/latest) 下載 **`ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip`** 並**完整解壓縮**。
2. 雙擊執行 **`安裝漢化.bat`**（支援 PrismLauncher 與 CurseForge 自動偵測，亦可手動拖曳實例資料夾）。
3. 安裝程式會自動：
   - 備份原有的 `options.txt` 與任何覆蓋檔案至 `zh_tw_backup_<時間>/`。
   - 安裝資源包、75 份 FTB 任務翻譯與 KubeGroovy 語系檔。
   - 自動在 `options.txt` 中保留 `"vanilla"`、`"mod_resources"` 並將 `"file/ATM11-zh_tw-ResourcePack.zip"` 置於**最高優先權尾端**，同時設定 `lang:zh_tw`。
   - 執行一次快速漢化狀態診斷。
4. 啟動遊戲即可！
   - 隨時可雙擊 **`檢查漢化狀態.bat`** 檢查版本、優先權與本機模組覆蓋率。
   - 如需還原，雙擊 **`還原備份.bat`** 即可完整復原至安裝前狀態。

### 2. 多人伺服器端（FTB Quests 任務書必裝）

在 Minecraft 26.1 / FTB Quests 26.1 架構下，多人連線時的任務書翻譯由**伺服器端同步給玩家**：

1. 解壓縮一鍵安裝包，進入 **`server_patch/`** 資料夾。
2. 雙擊執行 **`安裝伺服器任務漢化.bat`**（或手動將 `server_patch/config/ftbquests/quests/lang/zh_tw/` 複製到伺服器根目錄的 `config/ftbquests/quests/lang/zh_tw/`）。
3. 於伺服器控制台執行 `/ftbquests reload` 或重新啟動伺服器，所有繁體中文玩家即可看到完整繁中任務書（不影響英文或簡體中文玩家）。

---

## 專案結構與本地建置

```text
atm11-zh-tw-project/
├── stage1_mods/          # 內建繁中 / 簡中轉繁中 (OpenCC s2twp + 台灣詞彙表) 與 CFPA 參考轉製
├── stage3_major/         # 10 大無現成資源模組全自翻（Aether II 天境 II、Ars Magica、Stellaris 等）
├── stage3_minor/         # 48 個中小型無現成資源模組全自翻
├── stage4_gaps_a/        # 核心高頻模組缺漏鍵補完（34 命名空間）
├── stage4_gaps_b/        # 其餘全模組缺漏鍵補完（102 命名空間）
├── stage4_chisel/        # Chisel 26,512 筆缺漏鍵全補完
├── stage4_kubegroovy/    # KubeGroovy 動態語系（197 鍵 + zh_tw.groovy）
├── stage5_guidebooks/    # 48 本遊戲內模組指南書（Patchouli / GuideME / Modonomicon）
├── quests/               # 75 份 FTB Quests 任務書 (.json5) 與 4 個 KubeGroovy 靜態語系
├── tools/                # 建置腳本 (build_installer.py)、QA 閘門 (qa_gate.py) 與轉換工具
└── dist/                 # QA_REPORT.md、VERSION_COMPATIBILITY.md（ZIP 發布於 GitHub Releases）
```

### 重新打包與 QA 驗證

在 ATM-11 實例根目錄執行：

```bash
python atm11-zh-tw-project/tools/build_installer.py
python atm11-zh-tw-project/tools/qa_gate.py
```
