# ATM-11 繁體中文（台灣 `zh_tw`）漢化包版本相容性與驗證指南

本文件說明 `ATM11-zh_tw-ResourcePack.zip` 與 `ATM11-0.16.0-beta-zh_tw-OneClick-Installer.zip` 在不同版本 **All the Mods 11 (ATM-11)** 與單人／多人伺服器環境下的相容性與注意事項。

---

## 1. 版本相容性總表

| ATM-11 版本 | Minecraft / NeoForge 版本 | 資源包 `pack_format` | 相容狀態 | 備註 |
| :--- | :--- | :---: | :---: | :--- |
| **`0.16.0-beta`**（基準版本） | MC `26.1.2` / NeoForge `26.1.2.130` | `84` | **完全相容（原生）** | 100% 針對此版本建置與驗證（含全部模組、75 份 FTB 任務書與 48 本遊戲內指南書）。 |
| **`0.15.0-beta`** | MC `26.1.2` / NeoForge `26.1.2.126` | `84` | **完全相容（零錯誤）** | FTB Quests（75 檔）與 KubeGroovy（4 命名空間）與 `0.16.0-beta` 完全一致；僅 `0.15.0` 仍含 `nochatreports`（該模組本身已內建語系），其餘 `0.16.0` 新增的 6 個模組語系在 `0.15.0` 會被 Minecraft 安全忽略。 |

---

## 2. 資源包載入優先權說明（重要）

在 Minecraft 的 `options.txt` 中，`resourcePacks` 陣列的**越後方優先權越高**。

- 正確格式範例：
  ```text
  resourcePacks:["vanilla","mod_resources","file/ATM11-zh_tw-ResourcePack.zip"]
  lang:zh_tw
  ```
- 一鍵安裝程式（`安裝漢化.bat` / `install_zh_tw.ps1`）會自動保留 `"vanilla"` 與 `"mod_resources"`，並將 `"file/ATM11-zh_tw-ResourcePack.zip"` 置於**最尾端（最高優先權）**，確保漢化語系能正確覆蓋各模組的預設翻譯。
- 若使用手動安裝，請務必於遊戲內「選項 → 資源包」將 `ATM11-zh_tw-ResourcePack.zip` 移至右側列表的**最上方**。

---

## 3. 單人模式 vs. 多人伺服器（FTB Quests 特別注意事項）

- **單人模式（Singleplayer）**：
  執行一鍵安裝後，FTB Quests 的 75 個 `.json5` 任務翻譯檔會直接安裝到 `minecraft/config/ftbquests/quests/lang/zh_tw/`，啟動遊戲並選擇「繁體中文（台灣）」即可立即生效。
- **多人伺服器（Multiplayer）**：
  在 **FTB Quests 26.1** 架構中，任務書翻譯表是由**伺服器端透過 `SyncTranslationTableMessage` 封包同步給玩家**。
  - 若僅在客戶端安裝漢化，多人遊玩時模組物品／介面會是繁體中文，但 **FTB 任務書仍會顯示伺服器端的語言（英文或簡體中文）**。
  - **解決方式**：請伺服器管理員直接雙擊執行安裝包內的 `server_patch/安裝伺服器任務漢化.bat`（或將 `server_patch/config/ftbquests/quests/lang/zh_tw/` 手動複製到伺服器的 `config/ftbquests/quests/lang/zh_tw/`），並在伺服器端執行 `/ftbquests reload` 或重新啟動伺服器，即可讓所有繁中玩家同步顯示繁體中文任務書！
  - 詳細步驟請參閱安裝包內的 `server_patch/伺服器端安裝說明.txt`。
- **FTB Quests `editing_locale` 鎖定提醒**：
  若曾開啟過任務編輯模式並將 `local/ftbquests/client-config.snbt` 中的 `editing_locale` 設為 `"en_us"`，任務書會強制以英文顯示。請在遊戲內任務設定清除 `editing_locale` 或將該欄位改回 `""`。

---

## 4. 30 秒遊戲內 5 點快速驗證清單

安裝完成並啟動遊戲後，建議依序確認以下 5 點：

1. **主選單與設定語言**：進入「選項 → 語言」，確認已選取 **繁體中文（台灣）(`zh_tw`)**；進入「資源包」，確認 **`ATM11-zh_tw-ResourcePack.zip`** 位於右側最上方且無紅色不相容警告。
2. **JEI 搜尋與工具提示**：開啟物品欄並在右側 JEI 搜尋「紅石」、「終界」、「ATM」或「方塊」，確認模組物品名稱與 Tooltip 顯示自然台灣繁體中文且無 `%s` 亂碼。
3. **FTB 任務書**：開啟 FTB Quests 任務書（預設快捷鍵或物品欄左上角圖示），確認章節標題、任務名稱與內文均為繁體中文（多人伺服器請確認已套用 `server_patch/`）。
4. **核心模組介面與遊戲內指南書**：開啟 FTB Chunks 地圖（`M`）、AE2 終端、FramedBlocks 方塊，或翻閱 Patchouli / GuideME / Modonomicon 遊戲內手冊（例如 AE2 指南、神化指南等），確認介面與書本內文皆已繁體中文化。
5. **自動診斷工具**：隨時可雙擊安裝包內的「`檢查漢化狀態.bat`」一鍵檢查資源包優先權、版本相容性、本機模組即時覆蓋率與 `logs/latest.log` 異常訊息。
