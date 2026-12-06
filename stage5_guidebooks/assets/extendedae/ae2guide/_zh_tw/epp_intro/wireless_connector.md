---
navigation:
    parent: epp_intro/epp_intro-index.md
    title: "ME無線聯結器"
    icon: extendedae:wireless_connect
categories:
- extended devices
item_ids:
- extendedae:wireless_connect
- extendedae:wireless_tool
---

# ME無線聯結器

<Row gap="20">
<BlockImage id="extendedae:wireless_connect" scale="6"></BlockImage>
<ItemImage id="extendedae:wireless_tool" scale="6"></ItemImage>
</Row>

ME無線聯結器可以像 <ItemLink id="ae2:quantum_link" />，但它具有有限的距離且無法
進行跨維度連線。 它僅支援一對一連線；請使用一個 <ItemLink id="extendedae:wireless_hub" />
用於多對多連線。

## 連線無線接入器

手持ME無線連線工具點選你想要連線的兩個無線接入器以將它們連線起來。

潛行點選以清除ME無線連線工具的當前設定。

當連線成功建立時，ME無線聯結器會改變其材質。

未連線的ME無線聯結器

<GameScene zoom="5" background="transparent">
  <ImportStructure src="../structure/wireless_connector_off.snbt"></ImportStructure>
</GameScene>

已連線的ME無線聯結器

<GameScene zoom="5" background="transparent">
  <ImportStructure src="../structure/wireless_connector_on.snbt"></ImportStructure>
</GameScene>

## 顏色

無線接入器可以像線纜一樣染色，並且只能連線到相同顏色的線纜和接入器。

你需要一個 <ItemLink id="ae2:color_applicator" /> 來給接入器染色。

你可以像這樣設定你的無線接入器：

<GameScene zoom="3" background="transparent" interactive={true}>
  <ImportStructure src="../structure/wireless_connector_setup.snbt"></ImportStructure>
</GameScene>

## 能量消耗

ME無線聯結器在距離較遠時會消耗更多能量。 距離-消耗曲線不是線性的，所以能量
當它們相距甚遠時，能耗會變得非常高。

你可以使用 <ItemLink id="ae2:energy_card" /> 來節省能量。 每張卡片可減少10%的能量消耗。

