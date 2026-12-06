---
navigation:
  parent: items-blocks-machines/items-blocks-machines-index.md
  title: "生長加速"
  icon: growth_accelerator
  position: 310
categories:
- machines
item_ids:
- ae2:growth_accelerator
---

# 生長加速器

<BlockImage id="growth_accelerator" p:powered="true" scale="8"/>

生長加速器極大地加速 [的生長](../ae2-mechanics/certus-growth.md) 賽特斯石英或紫水晶，當放置在母巖相鄰位置時。

奇怪的是，它可以 *也* 加速各種植物的生長。

它透過向相鄰的方塊應用“隨機刻”來實現這一點，這會疊加在自然發生的隨機刻之上。
理論上這意味著 1 個加速器應該能讓作物生長速度比正常快約 90 倍，且效果會疊加。

<GameScene zoom="6" interactive={true}>
  <ImportStructure src="../assets/assemblies/growth_accelerator.snbt" />
  <IsometricCamera yaw="195" pitch="30" />
</GameScene>

能量可以透過頂部或底部提供，透過AE2的 [線纜](cables.md)，或其他模組的能量線纜。 它可以
接受應用能源2的電力 (AE) 或 Forge能量 (FE)。

要手動為其充能，放置一個 <ItemLink id="crank" /> 在頂部或底部並右鍵點選它。

頂部和底部可以透過其上的粉色通量細節來識別。

<GameScene zoom="6" background="transparent">
<ImportStructure src="../assets/assemblies/accelerator_connections.snbt" />
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

## 配方

<RecipeFor id="growth_accelerator" />
