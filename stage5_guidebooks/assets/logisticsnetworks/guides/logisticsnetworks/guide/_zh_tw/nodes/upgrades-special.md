---
item_ids: [logisticsnetworks:dimensional_upgrade, logisticsnetworks:mekanism_chemical_upgrade, logisticsnetworks:ars_source_upgrade, logisticsnetworks:network_upgrade]
navigation:
  title: 特種升級
  parent: nodes/index.md
  icon: logisticsnetworks:dimensional_upgrade
  position: 5
---

# 特種升級

特種升級不會改動節點的吞吐量上限，而是會解鎖**新能力**——跨維度升級可解鎖跨維度傳輸，網路升級可解鎖儲存網路訪問；二者均可和同節點中的[效能升級](upgrades-performance.md)協同使用。化學品升級和魔源升級物品保留未來相容使用，當前無作用。

升級欄位於[過濾器與升級](filters-upgrades.md)面板。它們不接受重複升級，但不重複的有效升級可以隨意新增。

## 跨維度升級

**解鎖跨維度傳輸。**&zwnj;若未安裝此升級，節點便僅能與同維度的節點交流。安裝跨維度升級之後，節點就可同其他維度的節點收發資源——主世界和地獄、終界和地獄，以及其他模組維度。

**傳輸兩端都需安裝。**&zwnj;輸出端和輸入端都需安裝跨維度升級。僅在其中一端安裝無效——引擎會在跨維度傳輸前檢查兩端的節點。

同維度內的傳輸不受此升級影響——未安裝此升級也可進行此類傳輸。

<RecipeFor id="logisticsnetworks:dimensional_upgrade" />

## 通用機械化學品升級

此物品保留未來相容使用。它當前不會解鎖化學品頻道和相應的傳輸能力。其配方僅會在載入有通用機械時出現。

<RecipeFor id="logisticsnetworks:mekanism_chemical_upgrade" fallbackText="安裝通用機械以解鎖此配方。" />

## 新生魔藝魔源升級

此物品保留未來相容使用。它當前不會解鎖魔源頻道和相應的傳輸能力。其配方僅會在載入有新生魔藝時出現。

<RecipeFor id="logisticsnetworks:ars_source_upgrade" fallbackText="安裝新生魔藝以解鎖此配方。" />

## 網路升級

**允許直接訪問儲存網路。**&zwnj;位於應用能源2/精緻儲存介面、且帶有此升級的節點可直接傳輸相連儲存網路中的物品和流體，與在[頻道設定](channel-settings.md)中描述的一致。未安裝此升級時，介面和其他的普通容器沒有區別，節點也只能看見介面內部儲存的資源。

位於介面、且需要訪問網路的所有節點均需安裝網路升級。其他方塊上的節點無需安裝。

此升級有兩個配方，兩儲存模組各對應一個。相應配方只會在安裝模組時出現。

<Recipe id="logisticsnetworks:network_upgrade_ae2" fallbackText="安裝應用能源2以解鎖此配方。" />

<Recipe id="logisticsnetworks:network_upgrade_refinedstorage" fallbackText="安裝精緻儲存以解鎖此配方。" />
