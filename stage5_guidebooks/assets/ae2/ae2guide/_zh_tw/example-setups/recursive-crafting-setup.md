---
navigation:
  parent: example-setups/example-setups-index.md
  title: "遞迴合成"
  icon: minecraft:netherite_upgrade_smithing_template
---

# 遞迴合成結構

正如在 [自動合成](../ae2-mechanics/autocrafting.md)，自動合成規劃演算法無法處理以下配方：其中
主要輸出是輸入之一。 例如，它無法處理克隆 <ItemLink id="minecraft:netherite_upgrade_smithing_template" />.

一種解決方案是使用 <ItemLink id="level_emitter" />的能力來偽裝成一個 [樣板](../items-blocks-machines/patterns.md).

這將用於開啟一個小型裝置，使其持續執行合成。 在這種情況下，我們將檢視一個結構
來克隆 <ItemLink id="minecraft:netherite_upgrade_smithing_template" />.

<RecipeFor id="minecraft:netherite_upgrade_smithing_template" />

***

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/recursive_recipe_setup.snbt" />

  <BoxAnnotation color="#dddddd" min="1 0 0" max="2 1 1">
        (1) 介面：設定為儲備所需的額外成分：鑽石和地獄石。
        <Row><ItemImage id="minecraft:diamond" scale="2" /> <ItemImage id="minecraft:netherrack" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.3 1 0.3" max="2.7 1.3 0.7">
        (2) 儲存狀態發信器：配置為“獄髓鍛造模板”，設定為“發出紅石訊號以合成物品”。
        <Row><ItemImage id="minecraft:netherite_upgrade_smithing_template" scale="2" /> <ItemImage id="crafting_card" scale="2" /></Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2 0 0" max="2.3 1 1">
        （3）輸入匯流排 #1：過濾為介面正在儲存的物品。裝有紅石卡。紅石模式設定為
        “收到訊號工作”。
        <Row>
        <ItemImage id="minecraft:diamond" scale="2" />
        <ItemImage id="minecraft:netherrack" scale="2" />
        <ItemImage id="redstone_card" scale="2" />
        </Row>
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 1 1" max="4 1.3 2">
        (4) 儲存匯流排 #1：優先順序設定為高於另一個儲存匯流排。非常重要。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="3 0 1" max="4 1 2">
        （5）分子裝配室：其中裝有用於複製鍛造臺樣板的樣板。

        ![樣板](../assets/diagrams/smithing_template_pattern_small.png)

        當你初次搭建它時，也已經手動向其中插入了鍛造模板。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="2.7 0 1" max="3 1 2">
        (6) 輸入匯流排 #2：處於其預設配置。
  </BoxAnnotation>

  <BoxAnnotation color="#dddddd" min="1 0 1" max="2 1 1.3">
        (7) 儲存匯流排 #2：過濾設定為“獄髓鍛造模板”。優先順序設定為低於另一個儲存匯流排。
        <ItemImage id="minecraft:netherite_upgrade_smithing_template" scale="2" />
  </BoxAnnotation>

<DiamondAnnotation pos="0 0.5 0.5" color="#00ff00">
        至主網路
    </DiamondAnnotation>

  <IsometricCamera yaw="15" pitch="30" />
</GameScene>

## 配置介面

* 該 <ItemLink id="interface" /> (1) 設定為儲備所需的額外成分：鑽石和地獄石。
* 該 <ItemLink id="level_emitter" /> (2) 配置為“獄髓鍛造模板”，並設定為“發出紅石訊號以合成物品”。
* 第一個 <ItemLink id="import_bus" /> （3）被過濾為介面正在儲存的物品。 它有一張紅石卡。 紅石模式設定為“收到訊號工作”。
* 第一個 <ItemLink id="storage_bus" /> (4) is set to a *更高* [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 於第二個儲存匯流排。
* 該 <ItemLink id="molecular_assembler" /> (5) 擁有用於複製鍛造模板的樣板，並且已經手動插入了一個鍛造模板。

  ![樣板](../assets/diagrams/smithing_template_pattern.png)

* 第二個 <ItemLink id="import_bus" /> (6) 處於預設配置。
* 第二個 <ItemLink id="storage_bus" /> （7）被過濾為“獄髓鍛造模板”。 它有一個 *更低* [優先順序](../ae2-mechanics/import-export-storage.md#storage-priority) 於第一個儲存匯流排。

## 工作原理

1. 該 <ItemLink id="level_emitter" /> 偽裝成一個 [樣板](../items-blocks-machines/patterns.md) 由於插入了
   <ItemLink id="crafting_card" /> 並設定為“發出紅石訊號以合成物品”。 因此，“獄髓鍛造模板”會出現在
   [終端](../items-blocks-machines/terminals.md) 作為一個有效的 [自動合成](../ae2-mechanics/autocrafting.md).
2. 當收到合成該物品的請求時，無論是來自玩家還是系統本身，等級發射器都會開啟。
3. 第一個 <ItemLink id="import_bus" /> 被等級發射器啟用，並拉出儲存在 <ItemLink id="interface" />.
4. 唯一 <ItemLink id="storage_bus" /> 網路上能夠儲存那些成分的是裝配機上的那個。
5. 該 <ItemLink id="molecular_assembler" /> 接收材料（內部已有1個鍛造臺樣板），並執行合成，產出2個鍛造臺樣板。
6. 第二個 <ItemLink id="import_bus" /> 提取1個鍛造臺樣板。
7. 第一個儲存匯流排擁有更高的優先順序，因此該鍛造樣板會返回到裝配機中。
8. 第二個 <ItemLink id="import_bus" /> 提取1個鍛造臺樣板。
9. 裝配機無法接收另一個鍛造樣板，因此第二個鍛造樣板會進入優先順序較低的儲存匯流排，將其插入介面中。
10. 該 <ItemLink id="interface" />，未設定為儲備鍛造樣板，將其將其存入網路。