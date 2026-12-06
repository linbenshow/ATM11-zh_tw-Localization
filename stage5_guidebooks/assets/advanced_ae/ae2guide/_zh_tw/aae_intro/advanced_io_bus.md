---
navigation:
  parent: aae_intro/aae_intro-index.md
  title: "ME高階IO匯流排"
  icon: advanced_ae:advanced_io_bus_part
categories:
  - advanced items
item_ids:
  - advanced_ae:advanced_io_bus_part
---

# ME高階IO匯流排

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../structure/cable_advanced_io_bus.snbt"></ImportStructure>
</GameScene>

ME高階IO匯流排是一種與外部容器互動的強大工具。 它是透過將一個
<ItemLink id="advanced_ae:import_export_bus_part"/> 和一個 <ItemLink id="advanced_ae:stock_export_bus_part"/>. 它繼承了
其兩個母體的功能。 此外，高階IO匯流排的基礎速度是基礎速度的8倍
速度的 <ItemLink id="ae2:export_bus"/>. 它需要一些時間來加速，但在
完全升級時，速度極快。

## 匯出

ME高階IO匯流排將根據其過濾器匯出物品，達到固定數量後停止。 在使用者介面的左側
還有一個配置允許使用者選擇調節物品的存量。

## 匯入

ME高階IO匯流排還會匯入任何未被過濾用於匯出的物品。 匯入和匯出操作是
分別計算，因此匯流排不會卡在執行其中某一種操作上。 當匯流排被配置為調節模式時，它將
優先匯入任何超過設定數量的物品。 如果還有任何剩餘操作，它將匯入未被過濾的物品。

<RecipeFor id="advanced_ae:advanced_io_bus_part"/>