---
navigation:
  parent: aae_intro/aae_intro-index.md
  title: "ME吞吐量監控器"
  icon: advanced_ae:throughput_monitor
categories:
  - advanced items
item_ids:
  - advanced_ae:throughput_monitor
  - advanced_ae:throughput_monitor_configurator
---

# ME吞吐量監控器

<GameScene zoom="8" background="transparent">
<ImportStructure src="../structure/throughput_monitors.snbt"></ImportStructure>
<IsometricCamera yaw="195" pitch="30" />
</GameScene>

吞吐量監控器是監控器的一個子型別。 它們提供與 <ItemLink id="ae2:storage_monitor" />
相同的功能，並增加了一個吞吐量計。 我將追蹤單個物品/流體型別，並在其數量發生變化時進行監控
數量，向使用者顯示每秒的數量。

它 *不* 需要一個通道。

## 按鍵繫結

*   手持物品右鍵點選或手持流體容器雙擊右鍵點選，將監控器設定為該物品/流體。
*   空手右鍵點選以清除監控器。
*   空手潛行右鍵點選以鎖定監控器。

## 吞吐量監控組態器

<ItemImage id="advanced_ae:throughput_monitor_configurator" scale="4"></ItemImage>

吞吐量監控組態器是一種用於更改顯示資料的工具。 手持監控器右鍵點選
將在三個選項之間迴圈切換：

* 每刻物品數
* 每秒物品數
* 每分鐘物品數

注意：切換模式後，讀數可能需要一段時間才能穩定，因此不要相信初始值！