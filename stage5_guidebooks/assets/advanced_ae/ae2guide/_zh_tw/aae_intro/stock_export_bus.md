---
navigation:
  parent: aae_intro/aae_intro-index.md
  title: "ME庫存輸出匯流排"
  icon: advanced_ae:stock_export_bus_part
categories:
  - advanced items
item_ids:
  - advanced_ae:stock_export_bus_part
---

# ME庫存輸出匯流排

<GameScene zoom="8" background="transparent">
  <ImportStructure src="../structure/cable_stock_export_bus.snbt"></ImportStructure>
</GameScene>

ME庫存輸出匯流排可以配置為匯出精確數量的過濾物品堆。 它會追蹤數量
當前存在的數量，它就不會插入超過該數量的物品。 要配置它，開啟 GUI，拖拽
將想要的物品拖入過濾欄位，然後使用滑鼠中鍵，你可以配置數量。 請注意它不會
調節輸出，這意味著如果目標容器中的物品/流體超過配置的
數量。