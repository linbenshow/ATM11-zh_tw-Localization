---
navigation:
  title: ComputerCraft
  parent: integrations/index.md
  position: 1
---

# ComputerCraft

安裝有[CC: Tweaked](https://modrinth.com/mod/cc-tweaked)時，電腦會成為外設。指令碼能讀取電腦介面中的所有內容——網路、頻道、節點、節點表、實時I/O遙測資料，並能在顯示器上顯示。

## 連線

在電腦旁放置CC計算機，或也可用有線調變解調器連結。外設型別為`logistics_computer`：

```lua
local lc = peripheral.find("logistics_computer")
```

## 所有權

電腦屬於放置它的玩家。指令碼只會看見該玩家能看見的網路，受服務端的節點訪問規則和FTB Teams影響。所有人都可透過與該電腦建立連線的CC計算機讀取這些網路，務必保證安全。

在相關特性加入前放置的電腦沒有所有者。若需與ComputerCraft協作，應先破壞後再次放置。

## 方法

`net`代表網路ID或其全名。頻道列表按介面順序排列，列表各元素的`index`即為[I/O監視器](../computer/io-monitor.md)中顯示的`CH`數，從0起始。也即，CH0對應`channels[1]`。圖邊（下表edges）下的`channels`中也為CH數。

| 方法               | 返回值                                                                                                              |
| ------------------ | ------------------------------------------------------------------------------------------------------------------- |
| `listNetworks()`   | `{ {id, name, nodeCount, starred, color, createdAt}, ... }`                                                         |
| `getChannels(net)` | `{ {index, name, type, nodeCount}, ... }`：頻道下沒有啟用的節點時`type`為nil                                        |
| `getNodes(net)`    | `{ {id, label, block, pos, attachedPos, dimension, visible, highlighted}, ... }`：僅包含載入的節點                  |
| `getGraph(net)`    | `{ name, totalNodes, vertices, edges }`：vertices下有`key, label, x, y, nodes`；edges下有`from, to, type, channels` |
| `watch(net)`       | 開始記錄該電腦的遙測資料                                                                                            |
| `unwatch(net)`     | 停止記錄                                                                                                            |
| `getFlow(net)`     | 上一次遙測取樣資料，在第一秒前呼叫返回nil；網路未被監測則報錯                                                       |

型別可為`item`、`fluid`、`energy`。

## 實時遙測資料

在`watch`後，每秒都會有`logistics_flow`事件到達：

```lua
local _, side, networkId, sample = os.pullEvent("logistics_flow")
-- sample.channels[1].total, sample.channels[1].resources[1].displayName
```

每一個頻道都有其`index`、`type`、`total`（該秒內傳輸的量，單位與I/O監視器一致），以及`resources`（前16種物品或流體，均有其`kind`、`name`、`displayName`、`amount`）。能量頻道的resouces列表為空。

計算機重啟或斷連時監測即會結束，因此需在`startup`指令碼中呼叫`watch`。所有者失去網路訪問權，或網路被刪除時，監測也會結束，且不會報錯。

## 示例

在相連的顯示器上顯示所有頻道的實時速率：

```lua
local lc = peripheral.find("logistics_computer")
local mon = peripheral.find("monitor")
local net = "Main Base"

mon.setTextScale(0.5)
lc.watch(net)
while true do
  local _, _, _, sample = os.pullEvent("logistics_flow")
  mon.clear()
  for i, ch in ipairs(sample.channels) do
    mon.setCursorPos(1, i)
    mon.write(("CH%d %-8s %d/s"):format(ch.index, ch.type or "-", ch.total))
  end
end
```
