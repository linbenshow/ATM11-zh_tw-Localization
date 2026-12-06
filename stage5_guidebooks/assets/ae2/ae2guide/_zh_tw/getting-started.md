---
navigation:
  title: "入門指南 (1.20+)"
  position: 10
---

<div class="notification is-info">
  以下資訊僅適用於 Minecraft 1.20 及更新版本中的應用能源2。
</div>

# 入門指南

## 獲取初始材料

<GameScene zoom="4" background="transparent">
  <ImportStructure src="assets/assemblies/meteor_interior.snbt" />
</GameScene>

要開始使用應用能源2，首先必須找到一個 [隕石](ae2-mechanics/meteorites.md). 這些相當常見，並且傾向於在地形中留下巨大的空洞，所以你在旅途中可能已經遇到過。
如果你還沒有，你可以合成一個 <ItemLink id="meteorite_compass" />，它將指向最近的 <ItemLink id="mysterious_cube" />.

一旦你找到了隕石，就向其中心挖掘。 你會找到賽特斯石英簇、賽特斯石英芽、 [賽特斯石英母巖](items-blocks-machines/budding_certus.md) 多種型別的母巖，以及中心處的一個神秘方塊。

挖掘賽特斯石英簇以及你發現的任何賽特斯石英方塊。 你也可以挖取賽特斯石英母巖方塊，但如果沒有絲綢之觸，它們將降低1個等級。

不要破壞任何無瑕的賽特斯石英母巖，因為即使使用絲綢之觸，它們也會退化為有瑕的賽特斯石英母巖，並且無法修復回無瑕狀態。

此外，開採隕石中心的神秘方塊以獲得全部4個壓印模板。

## 種植賽特斯石英

<GameScene zoom="4" background="transparent">
<ImportStructure src="assets/assemblies/budding_certus_1.snbt" />
</GameScene>

水晶石英芽將從 [賽特斯石英母巖](items-blocks-machines/budding_certus.md)，類似於紫水晶。 如果你破壞了一個未完成
生長，它會掉落一個 <ItemLink id="certus_quartz_dust" />，不受時運影響。 如果你破壞一個完全長好的簇，它將掉落四個
<ItemLink id="certus_quartz_crystal" />，而時運會增加這個數量。

賽特斯石英母巖共有4個等級：無瑕、有瑕、開裂和損壞。

<GameScene zoom="4" background="transparent">
<ImportStructure src="assets/assemblies/budding_blocks.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

每次晶體生長一個階段，母巖就有機會降級一個階段，最終變成
一塊普通的賽特斯石英方塊。 可透過將母巖（或一塊
賽特斯石英塊）在水中，配以一個或多個 <ItemLink id="charged_certus_quartz_crystal" />.

<RecipeFor id="damaged_budding_quartz" />

無瑕的賽特斯石英母巖不會退化，並且會無限生成賽特斯石英。 然而，它們無法被合成或移動
需要用鎬挖掘，即使附魔了絲綢之觸也是如此。 （它們 *會* 透過空間儲存進行移動 [空間儲存](ae2-mechanics/spatial-io.md) though)

水晶石英芽單獨生長時非常緩慢。 幸運的是， <ItemLink id="growth_accelerator" /> 極大地
當放置在母巖旁邊時，會加速這一過程。 你應該優先製作幾個。

<GameScene zoom="4" background="transparent">
<ImportStructure src="assets/assemblies/budding_certus_2.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

如果你沒有足夠的石英來製作一個 <ItemLink id="energy_acceptor" /> 或 <ItemLink id="vibration_chamber" />,
你可以製作一個 <ItemLink id="crank" /> 並把它裝在你的加速器末端。

自動收穫賽特斯石英是 [此處描述](example-setups/simple-certus-farm.md).

## 福魯伊克斯的一點補充說明

你還需要另一種材料：福魯伊克斯，你在製作生長加速器時已經接觸過了。 它是透過將充能賽特斯石英、紅石和地獄石英扔進水中製成的。 自動完成這一步就“留給讀者作為練習”了。

該 <ItemLink id="charger" /> 是生產 <ItemLink id="charged_certus_quartz_crystal" />，如果你還沒有製作過的話。

## 壓印處理器

在搜刮隕石的過程中，你應該透過破壞神秘方塊找到了四個“模版”。 這些用於 <ItemLink id="inscriber" /> 以製作三種型別的處理器。

<ItemGrid>
  <ItemIcon id="silicon_press" />

  <ItemIcon id="logic_processor_press" />

  <ItemIcon id="calculation_processor_press" />

  <ItemIcon id="engineering_processor_press" />
</ItemGrid>

壓印器是一種分方位的機器，很像原版的熔爐。 從頂部或底部插入會將物品放入頂部或底部欄位，從側面或背面插入則會放入中心欄位。 產物可以從側面或背面取出。

為了便於使用漏斗進行自動化（並可能減少管道義大利麵），壓印器可以用 <ItemLink id="certus_quartz_wrench" />.

製備幾種每種型別的處理器，為下一步製作一個非常基礎的ME系統做準備。 自動化處理器生產是“[留給讀者作為練習](example-setups/processor-automation.md)".

## 物質能量技術：ME網路與儲存

### 什麼是ME儲存？

它的發音是“Emm-Eee”，代表物質能量（Matter Energy）。

物質能量是應用能源2的核心元件；它就像一個瘋狂科學家版本的多方塊箱子。
它可以徹底改變你的儲存狀況。 ME與Minecraft中的其他儲存系統截然不同，
可能需要一些跳出常規的思維才能習慣。 但一旦你開始使用，在微小的空間中儲存海量物品
空間和多個訪問終端，這只是未來可能實現的冰山一角。

### 開始使用我需要知道什麼？

首先，ME將物品儲存在其他物品中，這些物品被稱為 [儲存單元；共有5個等級，容量逐級提升](items-blocks-machines/storage_cells.md).
共有5個等級，儲存容量逐級遞增。
要使用儲存元，必須將它放入 <ItemLink id="me_chest" /> 或一個 <ItemLink id="drive" />.

該 <ItemLink id="me_chest" /> 會在儲存元件放入後立即顯示其內容，而你
可以像在 <ItemLink id="minecraft:chest" />，但其中的物品是
實際上儲存在儲存元中，而不是 <ItemLink id="me_chest" /> 本身。

該 <ItemLink id="me_chest" /> 非常視情況而定，且實用性有限。 要想真正
利用應用能源 2，你需要搭建一個 [ME網路](ae2-mechanics/me-network-connections.md).

## 你的第一個ME系統

現在你已經擁有了應用能源2所需的所有基礎材料和機器，可以搭建你的第一個ME（質能）系統了。 這將是一個非常基礎的版本：沒有自動合成，沒有物流，只有簡潔、實用的可搜尋儲存。

<GameScene zoom="6" interactive={true}>
<ImportStructure src="assets/assemblies/tiny_me_system.snbt" />

</GameScene>

*   你的原料列表：
    * 1x <ItemLink id="drive" />
    * 1x <ItemLink id="terminal" /> 或 <ItemLink id="crafting_terminal" />
    * 1x <ItemLink id="energy_acceptor" />
    * 少量 [線纜](items-blocks-machines/cables.md)，可以是玻璃、覆蓋或智慧，但不能是緻密
    * 少量 [儲存元件](items-blocks-machines/storage_cells.md)，建議使用 4k 型別的以獲得良好的
    容量和型別（這樣做會更高效以 [分割槽](items-blocks-machines/cell_workbench.md) 4k和1k的混合組合，不過這個複雜問題我們現在不深入討論）
---
1.  將驅動器放置在地上。
2.  能源接收器（以及幾個其他 AE2 [裝置](ae2-mechanics/devices.md)）有 2 種模式，立方體和平板。 它們可以在合成終端中相互切換。 如果你的能源接收器是立方體模式，請將其放置在驅動器旁邊。 如果它是一個平整的方塊，就在驅動器上放置一根管道，並將經驗轉換器放在其上。
3.  使用你喜歡的能源模組中的線纜、管道或潮湧核心，將能源接入能源接收器。
4.  在驅動器上方放置一根電纜（或者放置在視線高度），然後在上面放置你的終端或合成終端。
5.  將你的儲存元件放入驅動器中
6.  收益
7.  調整終端的設定
8.  盡情享受你那無上的力量與能力吧
9.  請意識到，從宏觀角度來看，這個網路其實相當小

### 擴充套件你的網路

現在你有了一些基礎儲存，以及訪問這些儲存的途徑。 這是個不錯的開端，但你可能想要
自動化某些處理流程。

一個很好的例子是放置一個 <ItemLink id="export_bus" /> 放在熔爐頂部，用於投入礦石，
和一個 <ItemLink id="import_bus" /> 放在熔爐底部，用於取出冶煉後的礦石。

該 <ItemLink id="export_bus" /> 可讓你將物品從網路匯出至所連線的
物品欄中一樣新增和移除物品，而 <ItemLink id="import_bus" /> 從連線的容器中提取物品進入
該網路。

### 超越極限

此時你可能已經接近8個左右的 [裝置](ae2-mechanics/devices.md).
一旦達到9個裝置，你就得開始管理 [通道](ae2-mechanics/channels.md).
許多裝置——但並非全部——需要通道才能運作。

預設情況下，一個網路最多支援8個通道，一旦超過這個限制，你就必須新增
一個 <ItemLink id="controller" /> 到你的網路。 這允許你大幅擴充套件你的網路。
[智慧管道能讓你看清通道在你的網路中的路由情況。](items-blocks-machines/cables.md) 將允許你檢視通道是如何透過網路進行路由的。 在開始時大量使用它們，以瞭解通道的作用方式，或者如果你有很多紅石和螢光石的話。
