---
navigation:
  parent: aae_intro/aae_intro-index.md
  title: "量子計算機"
  icon: advanced_ae:quantum_core
categories:
  - advanced devices
item_ids:
  - advanced_ae:quantum_unit
  - advanced_ae:quantum_core
  - advanced_ae:quantum_structure
  - advanced_ae:quantum_accelerator
  - advanced_ae:quantum_multi_threader
  - advanced_ae:quantum_storage_128
  - advanced_ae:quantum_storage_256
  - advanced_ae:data_entangler
---

# 量子計算機

量子計算機是一種特殊的合成計算機。 它能夠執行無限數量的合成任務
請求，只要它有足夠的合成儲存器。

<GameScene zoom="2" background="transparent">
  <ImportStructure src="../structure/quantum_computer_multiblock.snbt"></ImportStructure>
</GameScene>

## 量子核心

<BlockImage id="advanced_ae:quantum_core" p:powered="true" p:formed="true" scale="4"></BlockImage>

量子核心是量子計算機的心臟。 它擁有256M的合成儲存器和8個處理核心，
本身。 它是唯一能單獨構建完整量子計算機並提供全部功能的方塊，
量子計算機 然而，若將其用於構建多方塊結構，則可建立出更強大的計算機。 當用作
獨立計算機必須透過帶有聯結器的上側或下側供電。

## 量子儲存單元

<Row gap="20">
<BlockImage id="advanced_ae:quantum_storage_128" scale="4"></BlockImage>
<BlockImage id="advanced_ae:quantum_storage_256" scale="4"></BlockImage>
</Row>

這些方塊可擴充套件量子核心的合成儲存空間。 它們有效地增加了併發任務
量子計算機能夠執行的 有兩種容量變體，分別為128M和256M。

## 量子資料糾纏器

<BlockImage id="advanced_ae:data_entangler" scale="4"></BlockImage>

資料糾纏器是一種特殊的方塊，它會影響多方塊結構中所有存在的儲存方塊。 它們使儲存方塊
能夠在多個維度中儲存資料，實際上將其儲存容量乘以4。 只能放置一個
在每個量子計算機多方塊結構中。

## 量子計算機加速器

<BlockImage id="advanced_ae:quantum_accelerator" scale="4"></BlockImage>

量子加速器為量子計算機多方塊結構增加8個並行處理單元。 需要注意的是，所有合成
量子計算機執行的程式能夠共享所有的並行處理單元，因此投入
大量的這些。

## 量子多執行緒處理器

<BlockImage id="advanced_ae:quantum_multi_threader" scale="4"></BlockImage>

與資料糾纏器類似，多執行緒處理器使加速器能在不同維度中執行額外執行緒，
將其並行處理能力乘以4。 每個量子計算機多方塊結構中只能放置一個。

## 量子結構

<Row gap="20">
<BlockImage id="advanced_ae:quantum_structure" scale="4"></BlockImage>
<BlockImage id="advanced_ae:quantum_structure" p:formed="true" p:powered="true" scale="4"></BlockImage>
</Row>

這些方塊構成了量子計算機的框架。 它們用作構建量子計算機的基礎方塊，並且
將所有裝置連線在一起。

## 多方塊結構

要構建一個多方塊量子計算機，必須遵循一些規則：
- 最大尺寸為7x7x7（外部尺寸）；
- 多方塊結構內部不能存在任何空隙。 它們可以填入 <ItemLink id="advanced_ae:quantum_unit" />
而不會帶來額外收益；
- 恰好一個 <ItemLink id="advanced_ae:quantum_core" />;
- 最多一個 <ItemLink id="advanced_ae:data_entangler" />;
- 最多一個 <ItemLink id="advanced_ae:quantum_multi_threader" />;
- 外層的所有方塊必須是 <ItemLink id="advanced_ae:quantum_structure" />;
- 內部不能有任何方塊 <ItemLink id="advanced_ae:quantum_structure" />.

## 伺服器配置

多項數值可透過伺服器配置進行調整。 例如：
- 多方塊結構最大尺寸；
- 每個量子計算機加速器中的並行處理單元；
- 量子多執行緒處理器的最大數量；
- 多執行緒處理器執行緒乘數值；
- 資料糾纏器的最大數量；
- 資料糾纏器儲存乘數值；

你的例項限制可透過物品的提示資訊檢視。