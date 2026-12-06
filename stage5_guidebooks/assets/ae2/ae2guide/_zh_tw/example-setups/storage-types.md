---
navigation:
  parent: example-setups/example-setups-index.md
  title: "儲能盒型別與網路潔淨度"
  icon: drive
---

# 各種型別的儲存與保持網路有序

使用過濾器， [分割槽](../items-blocks-machines/cell_workbench.md)，以及 [儲存優先順序](../ae2-mechanics/import-export-storage.md#storage-priority),
你可以為各種不同型別的物品設定多個儲存等級。

儲存型別通常是：
* 通用儲存，用於存放那些你可能只有幾個到幾千個的零散物品。 這使用了小型 [儲存元件](../items-blocks-machines/storage_cells.md),
like 4k or 16k.
* 大容量儲存，用於存放你擁有數千個以上的物品，如鵝卵石或鐵。 這使用像256k這樣的大元件
或來自MEGA附屬的儲存元件。
* 位於農場的本地儲存，如 [專用本地儲存](specialized-local-storage.md) 以及 
[各種](simple-certus-farm.md) [賽特斯](semiauto-certus-farm.md) [農場](advanced-certus-farm.md).

優先順序的設定使得當物品被倒入主網路時，它首先嚐試將其儲存在專用
大容量或本地儲存，如果無法做到（由於過濾器和分割槽），它會將物品放入通用儲存。
這意味著物品不會主動從一個儲存移動到另一個儲存，而是在進入和離開網路時“遷移”。
若要主動移動物品，請使用 <ItemLink id="io_port" />.

<GameScene zoom="3" interactive={true}>
  <ImportStructure src="../assets/assemblies/network_storage_types.snbt" />

    <BoxAnnotation color="#33dd33" min="11 0 1" max="12 1.3 2" thickness="0.05">
        大容量儲存。在這種情況下，這是一個在抽屜等大容量儲存上的帶過濾的儲存匯流排。該儲存匯流排被過濾為
        煤炭。它具有高優先順序，因此每當煤炭進入網路時，它都會進入此儲存匯流排，並且每當煤炭被 
        從網路中提取時，會從 *除此處以外的所有位置*，因此煤炭會“遷移”到此抽屜。

        重要提示：像抽屜這樣經過最佳化的容器是沒問題的，但大型 *un*且擁有許多欄位的最佳化容器，例如
        巨型箱子在搭配儲存匯流排使用時效能極差。
    </BoxAnnotation>

    <BoxAnnotation color="#33dd33" min="11 0 3" max="12 1 4" thickness="0.05">
        大容量儲存。在這種情況下，就是一個高優先順序驅動器中已分割槽的256k元件。該元件被分割槽為
        鵝卵石和鐵。它裝有均分卡，所以不會完全被鵝卵石填滿，從而留出
        沒有空間存放鐵。該驅動器具有高優先順序，因此每當鵝卵石或鐵進入網路時，它都會進入此儲存匯流排，
        並且每當從網路中提取鵝卵石或鐵時，會從 *除此處以外的所有位置*，因此鵝卵石和鐵會“遷移”到此儲存元件。
    </BoxAnnotation>

    <BoxAnnotation color="#33dddd" min="11 0 5" max="12 1 6" thickness="0.05">
        通用儲存。在這種情況下，就是一個裝滿16k元件的驅動器。這些元件未分割槽。驅動器具有中性優先順序
        （在此例中為0），因此每當有物品進入網路時，它會先進入指定的大容量或本地儲存，
        並且每當從網路中提取物品時，會優先從這裡提取，因此擁有專用儲存的物品自然
        從通用儲存中“遷移”出去。
    </BoxAnnotation>

    <BoxAnnotation color="#88ff88" min="11 0 8" max="12 1 9" thickness="0.05">
        這個IO埠在保持網路有序方面起著重要作用。因為儲存優先順序不 *主動*
        移動物品，通用儲存中使用的元件應定期透過IO埠“輪換”，以移動那些
        放入指定的儲存中。這會“整理”儲存，確保物品不會
        被儲存在多個地方。
    </BoxAnnotation>

    <BoxAnnotation color="#dd3333" min="14 0 11" max="15 1 12" thickness="0.05">
        位於刷怪場的本地儲存。該驅動器的儲存元件已按你想要保留的掉落物（如骨頭和箭矢）進行了分割槽。
        驅動器本身沒有被賦予優先順序，因為影響優先順序的是訪問子網的儲存匯流排
        來自主網。這些儲存元件裝有均分卡和溢位銷燬卡。
    </BoxAnnotation>

    <BoxAnnotation color="#dd3333" min="14 1 10" max="15 2.3 11" thickness="0.05">
        刷怪場處的本地儲存。這種儲存匯流排-介面設定允許主網路訪問該子網路的儲存。
        儲存匯流排被賦予了高優先順序，並過濾為子網上元件中儲存的物品。

        重要提示：由於子網中設定了垃圾桶，請務必過濾此儲存匯流排，否則它將開始銷燬物品
        *每一個進入網路的物品、流體等*!
    </BoxAnnotation>

    <BoxAnnotation color="#dd3333" min="14 0 9" max="15 1.3 10" thickness="0.05">
        刷怪場的本地儲存。這個放置在物質凝聚器上的儲存匯流排的優先順序被設定為低於驅動器。這意味著
        這樣無法進入驅動器中儲存元件的生物掉落物將會溢位到此處，並被處理掉。這很重要，
        以防止子網被隨機垃圾物品（如大部分已損壞的弓）塞滿。
    </BoxAnnotation>

    <BoxAnnotation color="#dd33dd" min="8 1 11.7" max="9 2.3 13" thickness="0.05">
        位於西瓜農場的本地儲存。該裝置使用了與各種賽特斯農場示例類似的方法。一個儲存匯流排
        在子網上將正在耕種的東西插入桶中。主網路上的另一個儲存匯流排（過濾為西瓜
        切片並具有高優先順序）讓主網路能夠訪問正在耕種的物品。
    </BoxAnnotation>

  <IsometricCamera yaw="270" pitch="30" />
</GameScene>
