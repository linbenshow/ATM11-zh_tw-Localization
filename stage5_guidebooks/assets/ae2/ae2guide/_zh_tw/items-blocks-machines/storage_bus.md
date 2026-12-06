---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "ME儲存匯流排"
  icon: storage_bus
  position: 220
categories:
- devices
item_ids:
- ae2:storage_bus
---

# 儲存匯流排

<GameScene zoom="8" background="transparent">
<ImportStructure src="../assets/blocks/storage_bus.snbt" />
</GameScene>

是否曾想過 *保留* 你的箱子怪物，而不是用某種合理的東西替換它？ 我們為你介紹儲存匯流排！

儲存匯流排將其接觸的容器轉變為 [網路儲存](../ae2-mechanics/import-export-storage.md).
它透過允許網路檢視該容器的內容，並向其推入和從中拉取物品來實現這一點
物品欄，以滿足……的需求 [裝置](../ae2-mechanics/devices.md) 它們可以向網路儲存推送和拉取物品。

由於AE2透過功能互動湧現機制的哲學理念 [裝置](../ae2-mechanics/devices.md)，你不必
必須 *必須* 使用儲存匯流排進行 *儲存*. 透過使用 [子網](../ae2-mechanics/subnetworks.md)
製作一個儲存匯流排（或多個儲存匯流排）的 *唯一* 網路上的儲存，你可以將其用作來源或目的地
用於物品傳輸。 例如，請參閱 [“管道子網路”](../example-setups/pipe-subnet.md).

重要提示：像抽屜這樣經過最佳化的大型容器是可以的，但大型 *未最佳化的* 擁有許多欄位的容器，例如
巨型箱子在搭配儲存匯流排使用時效能極差。

它們是 [線纜部件](../ae2-mechanics/cable-subparts.md).

## 過濾

預設情況下，該匯流排會儲存所有物品。 放入其過濾槽的物品將作為白名單，僅
允許儲存那些特定的物品。

物品和流體可以從JEI/REI中拖入欄位，即使你實際上沒有該物品。

手持流體容器（如桶或儲罐）右鍵，可將該流體設定為過濾器，而不是桶或儲罐物品。

## 優先順序

點選 GUI 右上角的扳手即可設定優先順序。
進入網路的物品將從最高優先順序的儲存開始，
它們的首個目的地。 如果兩個儲存具有相同的優先順序，
如果某個儲存已包含該物品，它們將優先使用該儲存而非其他
other. 任何經過過濾的儲存都將被視為已包含該物品
當與其他儲存處於同一優先順序組時。 從儲存中移出的物品將
從優先順序最低的儲存中移除。 這種優先順序系統意味著當物品被存入和取出時
從網路儲存中取出物品時，高優先順序的儲存會被填滿，而低優先順序的儲存會被清空。

## 設定

*   匯流排可以分割槽（過濾）為當前相鄰容器中已有的物品
*   儲存網路可以被設定為不允許或允許檢視匯流排無法提取的相鄰儲存空間中的物品。
    例如，儲存匯流排無法從中間的輸入槽中提取物品。 <ItemLink id="inscriber" />.
*   匯流排可以在插入和提取時過濾，或者僅在插入時過濾
*   匯流排可以是雙向、僅存入或僅取出的。

## 升級卡

儲存匯流排支援以下 [升級卡](upgrade_cards.md):

*   <ItemLink id="capacity_card" /> 增加過濾槽的數量
*   <ItemLink id="fuzzy_card" /> 讓匯流排根據耐久度進行過濾，和/或忽略物品NBT
*   <ItemLink id="inverter_card" /> 將過濾器從白名單切換到黑名單
*   <ItemLink id="void_card" /> 若所連線的容器已滿，則會刪除插入的物品。 對於防止農場備份堵塞很有用。 小心對儲存匯流排進行分割槽！

## 配方

<RecipeFor id="storage_bus" />
