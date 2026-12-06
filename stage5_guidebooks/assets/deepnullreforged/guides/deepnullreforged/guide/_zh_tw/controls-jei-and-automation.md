---
navigation:
  title: "控制、JEI 和自動化"
  icon: deepnullreforged:deepnull_dock
  position: 5
item_ids:
  - deepnullreforged:deepnull_dock
---

# 控制、JEI 和自動化

本頁涵蓋控制、傳輸行為、JEI 整合以及對接自動化。

## 熱鍵

- 從快捷欄開啟或關閉 DeepNull 或 DampNull
- 持握時迴圈切換選中的格子
- 切換手持的 Null 的傳輸鎖定

## DeepNull 控制

- `Shift + Scroll`：迴圈選擇欄位
- `Middle Click`：儘可能選擇匹配的已儲存方塊
- `Alt + Click`：在 GUI 中設定選中的格子
- `Alt + Arrow`：在 GUI 中移動物品
- `Ctrl + Click`：迴圈切換提取模式
- `P + Click`：迴圈切換放置模式

## DampNull 控制

- `Left Click`：選擇儲罐
- `Shift + Left Click`：清空儲罐
- `Shift + Right Click`：當傳輸功能解鎖時，與相容的儲罐或化學品進行傳輸

## 傳輸鎖定

當傳輸功能解鎖時：

- `Shift + Right Click` 在相容的容器或儲罐上嘗試將其內容推入其中
- 如果無法推入任何內容，它會嘗試將匹配的內容拉回
- 如果你指向的是普通方塊而不是傳輸目標，普通的放置行為仍然有效
- 如果你沒有指向可觸及的方塊， `Shift + Right Click` 開啟 GUI

## JEI 整合

JEI 合成轉移可以使用：

- 玩家物品欄
- 攜帶的 DeepNull 內容

支援的目標包括：

- 玩家 `2x2` 合成終端
- 原版工作臺
- 帶有標準合成矩陣的相容模組合成選單

## 轉接塢

對接站提供：

- 物品儲存器
- 流體儲存器
- 能量儲存
- 安裝化學品升級後的化學品儲存

這使其適用於管道、儲存匯流排、儲罐以及其他標準的 NeoForge 自動化系統。

## 相關頁面

- [配置和設定](config-and-settings.md)
- [轉接塢](docking-station.md)
