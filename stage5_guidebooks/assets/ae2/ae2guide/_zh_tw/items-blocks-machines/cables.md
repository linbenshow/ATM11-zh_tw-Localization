---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "線纜"
  icon: fluix_glass_cable
  position: 110
categories:
- network infrastructure
item_ids:
- ae2:white_glass_cable
- ae2:orange_glass_cable
- ae2:magenta_glass_cable
- ae2:light_blue_glass_cable
- ae2:yellow_glass_cable
- ae2:lime_glass_cable
- ae2:pink_glass_cable
- ae2:gray_glass_cable
- ae2:light_gray_glass_cable
- ae2:cyan_glass_cable
- ae2:purple_glass_cable
- ae2:blue_glass_cable
- ae2:brown_glass_cable
- ae2:green_glass_cable
- ae2:red_glass_cable
- ae2:black_glass_cable
- ae2:fluix_glass_cable
- ae2:white_covered_cable
- ae2:orange_covered_cable
- ae2:magenta_covered_cable
- ae2:light_blue_covered_cable
- ae2:yellow_covered_cable
- ae2:lime_covered_cable
- ae2:pink_covered_cable
- ae2:gray_covered_cable
- ae2:light_gray_covered_cable
- ae2:cyan_covered_cable
- ae2:purple_covered_cable
- ae2:blue_covered_cable
- ae2:brown_covered_cable
- ae2:green_covered_cable
- ae2:red_covered_cable
- ae2:black_covered_cable
- ae2:fluix_covered_cable
- ae2:white_covered_dense_cable
- ae2:orange_covered_dense_cable
- ae2:magenta_covered_dense_cable
- ae2:light_blue_covered_dense_cable
- ae2:yellow_covered_dense_cable
- ae2:lime_covered_dense_cable
- ae2:pink_covered_dense_cable
- ae2:gray_covered_dense_cable
- ae2:light_gray_covered_dense_cable
- ae2:cyan_covered_dense_cable
- ae2:purple_covered_dense_cable
- ae2:blue_covered_dense_cable
- ae2:brown_covered_dense_cable
- ae2:green_covered_dense_cable
- ae2:red_covered_dense_cable
- ae2:black_covered_dense_cable
- ae2:fluix_covered_dense_cable
- ae2:white_smart_cable
- ae2:orange_smart_cable
- ae2:magenta_smart_cable
- ae2:light_blue_smart_cable
- ae2:yellow_smart_cable
- ae2:lime_smart_cable
- ae2:pink_smart_cable
- ae2:gray_smart_cable
- ae2:light_gray_smart_cable
- ae2:cyan_smart_cable
- ae2:purple_smart_cable
- ae2:blue_smart_cable
- ae2:brown_smart_cable
- ae2:green_smart_cable
- ae2:red_smart_cable
- ae2:black_smart_cable
- ae2:fluix_smart_cable
- ae2:white_smart_dense_cable
- ae2:orange_smart_dense_cable
- ae2:magenta_smart_dense_cable
- ae2:light_blue_smart_dense_cable
- ae2:yellow_smart_dense_cable
- ae2:lime_smart_dense_cable
- ae2:pink_smart_dense_cable
- ae2:gray_smart_dense_cable
- ae2:light_gray_smart_dense_cable
- ae2:cyan_smart_dense_cable
- ae2:purple_smart_dense_cable
- ae2:blue_smart_dense_cable
- ae2:brown_smart_dense_cable
- ae2:green_smart_dense_cable
- ae2:red_smart_dense_cable
- ae2:black_smart_dense_cable
- ae2:fluix_smart_dense_cable
---

# 線纜

<GameScene zoom="3" background="transparent">
  <ImportStructure src="../assets/assemblies/cables.snbt" />
  <IsometricCamera yaw="180" pitch="30" />
</GameScene>

雖然ME網路也可以透過相鄰的ME相容機器建立，但線纜是
將ME網路延伸至更大的區域。

不同顏色的線纜可用於確保相鄰線纜不會相互連線，
允許 [通道](../ae2-mechanics/channels.md) 以便更高效地分配。 它們還會影響連線到它們的終端的顏色，
這樣你就不必把所有終端都弄成紫色的。 福魯伊克斯線纜可以連線到任何其他顏色的線纜。

值得注意的是， **通道與線纜顏色無關**. 線纜顏色的唯一作用是防止線纜相互連線。

## 重要提示

**如果你是AE2新手，對通道不熟悉，請儘可能使用智慧線纜和緻密智慧線纜。
它將顯示頻道如何在你的網路中路由，使其行為更易於理解。**

## 另一個提示

**這些不是用於傳輸物品、流體、能量等的管道。** 它們沒有內部容器，樣板供應器和機器不會“推送”
進入其中的內容；它們只是連線AE2 [裝置](../ae2-mechanics/devices.md) 連線在一起組成一個網路。

## 玻璃線纜

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/fluix_glass_cable.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

<ItemLink id="fluix_glass_cable" /> 是最簡單的線纜，且能傳輸能量
以及最多8個 [通道](../ae2-mechanics/channels.md). 它有 17 種不同的顏色，預設
為福魯伊克斯，並可以使用16種染料中的任意一種染成任意顏色。

合成彩色線纜時，用8根相同
型別的線纜圍繞任意一種染料（線纜的顏色無關緊要，但必須是相同型別：
玻璃、智慧等）。 你還可以用任何Forge相容的噴漆給線纜上色
刷子在世界上。

你可以用水桶與任意顏色的線纜合成以移除染料。

你可以用羊毛包裹線纜來製作 <ItemLink id="fluix_covered_cable" />，併合成 <ItemLink id="fluix_smart_cable" /> 以便更好地瞭解
你的 [通道](../ae2-mechanics/channels.md).

<RecipeFor id="fluix_glass_cable" />

<RecipeFor id="blue_glass_cable" />

## 外包線纜

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_covered_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

覆蓋線纜變體相比其 <ItemLink id="fluix_glass_cable" /> 對應物。 但它可以用於
作為一種替代的裝飾選擇，如果你更喜歡覆蓋線纜的外觀。

可以用與 <ItemLink id="fluix_glass_cable" />. 四個 <ItemLink id="fluix_covered_cable" /> 可以用
紅石和螢光石來製作 <ItemLink id="fluix_covered_dense_cable" />.

<Recipe id="network/cables/covered_fluix" />

<RecipeFor id="blue_covered_cable" />

## 緻密線纜

<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_covered_dense_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

更高容量的線纜。 可承載32個通道，而普通線纜只能承載8個。
但是，它不支援匯流排，因此你必須先從緻密線纜降級為
更細的線纜（例如 <ItemLink id="fluix_glass_cable" /> 或 <ItemLink id="fluix_smart_cable" />)，然後再使用匯流排或
面板。

緻密線纜會略微覆蓋通道的“最短路徑”行為：通道會走最短路徑到達
緻密線纜，然後透過該緻密線纜到達控制器的最短路徑。

<Recipe id="network/cables/dense_covered_fluix" />

<RecipeFor id="blue_covered_dense_cable" />

## 智慧線纜

<Row>
<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_smart_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>
<GameScene zoom="6" background="transparent">
  <ImportStructure src="../assets/assemblies/fluix_smart_dense_cable.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>
</Row>

雖然在外觀上與 <ItemLink id="fluix_covered_cable" /> 在外觀上有些相似，它們
提供診斷功能，透過線上纜上視覺化通道的使用情況，
頻道會顯示為沿著黑色條帶延伸的亮色線條，位於
線纜，讓你瞭解頻道是如何在
你的網路。 對於普通智慧線纜，前四個通道會以與
線纜，接下來的四個顯示為白線。 對於緻密智慧線纜，每條條紋代表4個通道。

在帶有 <ItemLink id="controller" />，線纜上的線條顯示了頻道所經過的確切路徑。

臨時網路上的智慧線纜將顯示全網路範圍內使用的通道數量，而不是流經該特定線纜的通道數量。

這些也可以用與 <ItemLink id="fluix_glass_cable" />.

<Recipe id="network/cables/smart_fluix" />

<Recipe id="network/cables/dense_smart_fluix" />

<RecipeFor id="blue_smart_cable" />
