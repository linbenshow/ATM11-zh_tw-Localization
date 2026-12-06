---
navigation:
  title: "ME請求器"
  icon: requester
  position: 100
item_ids:
  - merequester:requester
  - merequester:requester_terminal
---

# ME請求器

<Row>
  <ItemImage id="requester" scale="3"/>
  <ItemImage id="requester_terminal" scale="3"/>
</Row>

一個允許你將物品和流體保留在你的 [ME系統](ae2:getting-started.md#your-very-first-me-system) 庫存中。
<br/>

## 入門指南

要開始使用，放置一個 <ItemLink id="requester"/> 並將其連線到你的網路。 請確保將其連線到與你的
[自動合成](ae2:ae2-mechanics/autocrafting.md) 邏輯位於 它應該承載你的
[合成器CPU](ae2:ae2-mechanics/autocrafting.md#the-crafting-cpu) 和 <ItemLink id="ae2:pattern_provider"/>.

<RecipeFor id="requester"/>

為了讓 <ItemLink id="requester"/> 運作，你需要確保你想保持庫存的物品或流體有一個樣板
並且如果你作為玩家請求它們，也可以被合成。 它只會自動化請求本身。 合成由
[ME系統](ae2:getting-started.md#your-very-first-me-system).
<br/>

<FloatingImage src="assets/gui.png" align="right"/>

## 配置

首次開啟 <ItemLink id="requester"/> 第一次，你將看到請求設定的概覽。 單個
方塊可容納的可在配置檔案中調整。 GUI 的每一行代表一個單獨的請求。
<br/>

### 撥動開關

左側的核取方塊切換該行上配置的請求。 當請求被禁用時，不會進行任何檢查，且你的
請求將不會被維持。<br/>
這可以用來暫時禁用特定請求，或防止 <ItemLink id="requester"/> 在發出合成任務時
你仍在修改某一行。
<br/>

### 庫存物品

在第二列中，你可以指定想要保持庫存的物品。 這些欄位是虛擬欄位，不會容納實際的物品。 當
將物品拖入欄位，你可以右鍵點選將數量設為 1，或左鍵點選使用你正在拖拽的這組物品的數量。
當將裝有流體的桶拖入欄位時，你可以右鍵點選以設定其中的流體，或左鍵點選以設定桶本身。
你也可以按住 Shift 點選物品以快速設定物品型別。 如果你的物品欄中沒有想要的物品，你也可以拖拽
從應用能源支援的配方檢視器中將其拖入。
<br/>

### 庫存量

庫存量欄位指示要保持多少庫存。 首先指定要儲備的內容，然後輸入你想要的數值。 對於非物品請求，
該欄位將適應型別。 例如，顯示一個 `B` 以指示流體的桶。<br/>
噹噹前庫存低於指定數量時， <ItemLink id="requester"/> 將請求更多。
<br/>

### 批次製作數量

下一個輸入欄位指定了噹噹前庫存低於
庫存量欄位。<br/>
這可以用來減輕 [合成器CPU](ae2:ae2-mechanics/autocrafting.md#the-crafting-cpu) 以及合成中使用的機器
因為完整的數量將一次性被請求，而不是作為許多單獨的任務。
<br/>

### 提交按鈕

要應用對請求的更改，請在庫存量和批次大小欄位中輸入所需值，然後按回車鍵或點選
當前行右側的提交按鈕。 點選任何其他行會將值重置為之前的狀態。
<br/>

### 狀態條

輸入框和提交按鈕下方的進度條反映了請求的當前狀態。
<br clear="all" />
<br/>

## 狀態

以下狀態顯示在每個請求的狀態列中。
<br/>

### Gray - Empty

當前行被禁用或未指定任何庫存物品。
<br/>

### Green - Idling

目標庫存數量已達到，或者配置的請求沒有樣板。
<br/>

### 紅色 - 配料不足

系統缺少執行當前任務所需的原料。 一旦在
系統的壓力。
<br/>

### Yellow - Crafting

當前正在合成所需的請求。 請求機正在等待任務完成。<br/>
當此狀態啟用時，內部相應請求的 <ItemLink id="requester"/> 內的相應請求的設定將被鎖定，無法更改。
<br/>

### Purple - Exporting

該 <ItemLink id="requester"/> 已接收當前任務的所有結果，並正嘗試將其匯出到儲存系統中。<br/>
此狀態通常不可見。 如果它啟用時間過長，這意味著你的儲存系統中沒有足夠的空間。
<br/>

### 方塊外觀

如果任何 <ItemLink id="requester"/> 具有除待機或空以外的任何狀態時，它將改變其外觀。

<Row>
  <Column>
    未啟用
    <BlockImage id="requester" scale="3" p:active="false"/>
  </Column>
  <Column>
    啟用
    <BlockImage id="requester" scale="3" p:active="true"/>
  </Column>
</Row>
<br/>

## 終端

該模組還提供了一個名為 <ItemLink id="requester_terminal"/>. 它允許你訪問所有 <ItemLink id="requester"/>
從中心點在同一網路中

該終端具有與 <ItemLink id="ae2:pattern_access_terminal"/> 並允許你搜尋特定的請求。
由於所有 <ItemLink id="requester"/> 預設具有相同的名稱，所有請求都將歸類在
相同的標題處理。 如果你想要一個單獨的 <ItemLink id="requester"/> 在 <ItemLink id="requester_terminal"/>，你可以在其中重新命名它們
鐵砧或使用 <ItemLink id="ae2:name_press"/>.
