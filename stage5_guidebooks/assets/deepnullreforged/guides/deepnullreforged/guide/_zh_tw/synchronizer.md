---
navigation:
  title: "同步器"
  icon: deepnullreforged:synchronizer
  parent: items.md
  position: 32
item_ids:
  - deepnullreforged:synchronizer
---

# 同步器

<Column alignItems="center" fullWidth={true}>
  <ItemImage id="deepnullreforged:synchronizer" />
</Column>

同步器會儲存 Null 配置的快照，以便可以透過虛空工作臺將其恢復到另一個相容的 Null 中。

## 儲存內容

- 過濾器設定
- 升級配置設定
- 傳輸與行為開關
- 其他 Null 配置資料

它 **不** 複製儲存的物品、流體、化學品或能量。

## 使用

- 在虛空工作臺的 Sync 標籤頁中，將一個 Null 放入左側輸入槽，將一個同步器放入左側第二個欄位
- 按下 **備份** 將 Null 配置儲存到同步器中
- 放入一個新的相容的 Null 以及儲存了配置的同步器，然後按下 **恢復** 以應用儲存的設定
- 這兩個操作都需要 3 秒，並且會將 Null 和同步器返回到右側的兩個大型輸出欄位中

## 清理中

- 手持已配置的同步器在空中 Shift+右鍵點選以清除它
- 將已配置的同步器單獨放入任意合成網格中以清除它

## 合成

<RecipeFor id="deepnullreforged:synchronizer" fallbackText="See JEI for the current recipe." />
