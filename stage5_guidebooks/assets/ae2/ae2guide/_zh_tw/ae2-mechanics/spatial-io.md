---
navigation:
  parent: ae2-mechanics/ae2-mechanics-index.md
  title: "空間IO"
  icon: spatial_storage_cell_2
---

# 空間IO

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/spatial_storage_1x1x1.snbt" />

  <BoxAnnotation color="#33dd33" min="1 1 1" max="2 2 2">
        要移動的體積
  </BoxAnnotation>

  <IsometricCamera yaw="195" pitch="30" />

</GameScene>

空間IO是一種在你世界中剪下和貼上物理空間體積的方法。 可用於移動 <ItemLink id="flawless_budding_quartz" />,
在你的基地裡設定一個房間，可以隨時更換內部佈局以用於不同用途，甚至還能移動
終界傳送門！

其工作原理是 *交換* 所定義的體積與空間儲存維度中等大小的體積進行交換，將其中所有的
在傳送晶塔陣列與空間儲存維度之間，以及維度內物品與傳送晶塔陣列之間進行傳輸。

這意味著如果你有一種在維度間旅行的方法（空間IO *會* 被用來製作傳送器，
但這樣做非常複雜，有點不穩定，且超出了本指南的範圍），你可以像使用自定義大小的緊湊機器或口袋
尺寸。

# 多方塊結構搭建

空間IO需要其元件按特定排列才能運作，並定義要剪下和貼上的區域。

所有元件必須位於同一個 [網路](me-network-connections.md) 才能正常運作，且每個網路只能有一個
空間IO裝置位於同一網路上。 因此，建議使用 [子網路](subnetworks.md) 是建議使用的。

## 空間IO埠

<BlockImage id="spatial_io_port" p:powered="true" scale="4" />

該 <ItemLink id="spatial_io_port" /> 控制空間IO操作。 它會顯示多方塊結構的統計資料，並儲存
該 [空間儲存元件](../items-blocks-machines/spatial_cells.md)

它顯示
- 已儲存和最大 [能量](energy.md) 在網路中
- 執行該操作所需的能量。 這可能消耗非常大，並且是瞬間使用的，因此請確保你有足夠的儲備
  [能量單元](../items-blocks-machines/energy_cells.md) 來容納全部內容。
- 傳送晶塔陣列的效率
- 所定義體積的大小

要執行空間IO操作，請在輸入槽中放入一個空間儲存元，並向空間IO埠傳送一個紅石脈衝。
然後它將 *交換* 將傳送晶塔內的體積與空間儲存維度中的體積進行同步。 這意味著如果你傳送一些
將一組方塊傳送到空間儲存維度， *然後在傳送晶塔中放入另一組方塊*，將儲存單元放回輸入槽，
並再次觸發IO埠，第二組方塊將會消失，而第一組方塊將會重新出現。

**注意：定義音量範圍內的任何實體，包括你自己，都會被一同移動，如果你沒有辦法出去，你就會困於此地
在空間儲存維度中，處於一個黑暗而空無一物的箱體內。** 用它來惡作劇你的朋友吧！

## 傳送晶塔

<BlockImage id="spatial_pylon" p:powered_on="true" scale="4" />

<ItemLink id="spatial_pylon" /> 是空間IO裝置的主要組成部分，並定義要影響的體積。

該體積由傳送晶塔外部邊界框向內各方向收縮1格後所定義。

規則如下：
- 3x3x3的最小尺寸（定義了1x1x1的體積）
- 所有空間傳送晶塔必須位於外部邊界框內。
- 所有空間尖塔必須位於同一網路上
- 所有尖塔必須至少有2格高

例如，假設你想定義一個3x3x3的體積。 根據規則2，所有傳送晶塔必須位於圍繞目標區域的一個5×5×5外殼內。
你想要定義的體積。 它們可以採用幾乎任何配置，只要它們包含在該1格厚的
5x5x5 shell.

<GameScene zoom="4" interactive={true}>
<ImportStructure src="../assets/assemblies/spatial_storage_3x3x3_pylon_demonstration.snbt" />

<BoxAnnotation color="#33dd33" min="1 1 1" max="4 4 4">
        要移動的體積
  </BoxAnnotation>

<BoxAnnotation color="#3333ff" min="5 5 0" max="0 0 5">
  </BoxAnnotation>

<IsometricCamera yaw="195" pitch="30" />
</GameScene>

一個更合理的搭建方案如下：

<GameScene zoom="4" interactive={true}>
<ImportStructure src="../assets/assemblies/better_spatial_storage_3x3x3.snbt" />

<BoxAnnotation color="#33dd33" min="1 1 1" max="4 4 4">
        要移動的體積
  </BoxAnnotation>

<BoxAnnotation color="#3333ff" min="5 5 0" max="0 0 5">
  </BoxAnnotation>

<IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 效率

尖塔陣列的效率取決於你填充外殼的程度。 圍繞大體積的最小設定
將會非常低效且可能需要 *數十億* 的AE。

## 元件尺寸

一旦 [空間儲存元件](../items-blocks-machines/spatial_cells.md) 一旦被使用，它就會永久地定義一組XYZ尺寸（例如3×4×2）。
並與空間儲存維度中的一片空間體積關聯。 **在使用後，你無法重置、重新格式化或調整空間儲存元件的大小。
它已被使用。** 如果你想使用不同的尺寸，請製作一個新的儲存元。 

這些尺寸與元件名稱中的尺寸並不相同，一個16³元件可以擁有任意尺寸。 *最大至* 16x16x16

請注意該區域是有方向性的，無法旋轉。 2x2x3的體積與3x2x2的體積並不相同，即使它們的
相同大小。

如果空間單元的XYZ尺寸與定義的體積（在IO埠中可見）不匹配，IO埠將無法執行。