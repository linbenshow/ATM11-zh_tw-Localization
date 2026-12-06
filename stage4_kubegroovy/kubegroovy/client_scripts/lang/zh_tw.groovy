/**
 * Traditional Chinese (Taiwan / zh_tw) dynamic lang overrides for ATM-11 KubeGroovy.
 */

package client_scripts.lang

$ClientEvents.lang('zh_tw', allthemods -> {
  def georeMats = [
      [low: 'copper', name: '銅'],
      [low: 'iron', name: '鐵'],
      [low: 'tin', name: '錫'],
      [low: 'gold', name: '金'],
      [low: 'nickel', name: '鎳'],
      [low: 'coal', name: '煤炭'],
      [low: 'zinc', name: '鋅'],
      [low: 'lead', name: '鉛'],
      [low: 'silver', name: '銀'],
      [low: 'redstone', name: '紅石'],
      [low: 'lapis', name: '青金石'],
      [low: 'osmium', name: '鋨'],
      [low: 'quartz', name: '石英'],
      [low: 'aluminum', name: '鋁'],
      [low: 'uraninite', name: '晶質鈾'],
      [low: 'platinum', name: '鉑'],
      [low: 'diamond', name: '鑽石'],
      [low: 'emerald', name: '綠寶石'],
      [low: 'ancient_debris', name: '遠古遺骸'],
      [low: 'allthemodium', name: 'ATM 合金'],
      [low: 'vibranium', name: '振金'],
      [low: 'unobtainium', name: '難得素']
  ]

  for (def mat : georeMats) {
    allthemods.add("ritual.occultism.${mat.low}_catalyst.started", "${mat.name}觸媒儀式已開始")
    allthemods.add("ritual.occultism.${mat.low}_catalyst.finished", "${mat.name}觸媒儀式已完成")
    allthemods.add("ritual.occultism.${mat.low}_catalyst.interrupted", "${mat.name}觸媒儀式已中斷")
    allthemods.add("ritual.occultism.${mat.low}_transmutation.started", "${mat.name}轉化儀式已開始")
    allthemods.add("ritual.occultism.${mat.low}_transmutation.finished", "${mat.name}轉化儀式已完成")
    allthemods.add("ritual.occultism.${mat.low}_transmutation.interrupted", "${mat.name}轉化儀式已中斷")
  }

  def appflux = [
      [key: 'flux_housing', text: '通量元件外殼'],
      [key: '1k_flux_component', text: '1k ME 通量儲存組件'],
      [key: '4k_flux_component', text: '4k ME 通量儲存組件'],
      [key: '16k_flux_component', text: '16k ME 通量儲存組件'],
      [key: '64k_flux_component', text: '64k ME 通量儲存組件'],
      [key: '256k_flux_component', text: '256k ME 通量儲存組件'],
      [key: '1k_flux_cell', text: '1k ME FE 儲存元件'],
      [key: '4k_flux_cell', text: '4k ME FE 儲存元件'],
      [key: '16k_flux_cell', text: '16k ME FE 儲存元件'],
      [key: '64k_flux_cell', text: '64k ME FE 儲存元件'],
      [key: '256k_flux_cell', text: '256k ME FE 儲存元件'],
      [key: '1k_flux_portable', text: '1k 可攜式 FE 儲存元件'],
      [key: '4k_flux_portable', text: '4k 可攜式 FE 儲存元件'],
      [key: '16k_flux_portable', text: '16k 可攜式 FE 儲存元件'],
      [key: '64k_flux_portable', text: '64k 可攜式 FE 儲存元件'],
      [key: '256k_flux_portable', text: '256k 可攜式 FE 儲存元件'],
      [key: 'crystalline_wand', text: '結晶共鳴魔杖'],
      [key: 'inf_part', text: '無限能量儲存零件'],
      [key: 'inf_disk', text: '無限能量儲存磁碟'],
      [key: 'inf_block', text: '無限能量儲存方塊']
  ]

  for (def flux : appflux) {
    allthemods.add("ritual.allthemods.${flux.key}.started", "${flux.text}儀式已開始")
    allthemods.add("ritual.allthemods.${flux.key}.finished", "${flux.text}儀式已完成")
    allthemods.add("ritual.allthemods.${flux.key}.interrupted", "${flux.text}儀式已中斷")
  }

  allthemods.add('multiblock.occultism.meteoric_infusion', '隕石灌注祭壇')
  allthemods.add('book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.name', '隕石灌注祭壇')
  allthemods.add('book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.intro.title', '隕石灌注祭壇')
  allthemods.add('book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.description', '隕石灌注')
  allthemods.add('book.occultism.dictionary_of_spirits.pentacles.meteoric_infusion.intro.text', '在神秘方塊的奧秘之中，人們發現了關於隕石灌注祭壇的記載。隕石灌注祭壇能將蘊藏於神秘方塊中的奧秘能量灌注到物品之中。')
})
