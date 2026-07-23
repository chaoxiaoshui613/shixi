// assets/charts.js
(function() {
  var style = getComputedStyle(document.documentElement);
  var accent = style.getPropertyValue('--accent').trim();
  var accent2 = style.getPropertyValue('--accent2').trim();
  var accent3 = style.getPropertyValue('--accent3').trim();
  var ink = style.getPropertyValue('--ink').trim();
  var muted = style.getPropertyValue('--muted').trim();
  var rule = style.getPropertyValue('--rule').trim();
  var bg2 = style.getPropertyValue('--bg2').trim();
  var bg3 = style.getPropertyValue('--bg3').trim();
  var green = style.getPropertyValue('--green').trim();
  var amber = style.getPropertyValue('--amber').trim();
  var red = style.getPropertyValue('--red').trim();

  // --- Chart 1: Entity Type Distribution ---
  var chart1 = echarts.init(document.getElementById('chart-entity-type'), null, { renderer: 'svg' });
  chart1.setOption({
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)',
      appendToBody: true
    },
    color: [accent, accent2, accent3, amber, muted],
    series: [{
      type: 'pie',
      radius: ['40%', '70%'],
      center: ['50%', '50%'],
      avoidLabelOverlap: true,
      itemStyle: {
        borderRadius: 4,
        borderColor: bg2,
        borderWidth: 2
      },
      label: {
        show: true,
        formatter: '{b}\n({d}%)',
        color: ink,
        fontSize: 12,
        fontWeight: 600
      },
      labelLine: {
        lineStyle: { color: rule }
      },
      emphasis: {
        label: { fontWeight: 'bold', fontSize: 14 },
        itemStyle: { shadowBlur: 6, shadowColor: 'rgba(0,0,0,0.15)' }
      },
      data: [
        { value: 369, name: '概念 (concept)' },
        { value: 98, name: '缩略词 (acronym)' },
        { value: 65, name: '行话 (jargon)' },
        { value: 54, name: '产品 (product)' },
        { value: 5, name: '术语 (term)' }
      ]
    }],
    animation: false
  });
  window.addEventListener('resize', function() { chart1.resize(); });

  // --- Chart 2: Structural vs Semantic Relation Ratio ---
  var chart2 = echarts.init(document.getElementById('chart-rel-type'), null, { renderer: 'svg' });
  chart2.setOption({
    tooltip: {
      trigger: 'item',
      formatter: '{b}: {c} ({d}%)',
      appendToBody: true
    },
    color: [amber, accent],
    series: [{
      type: 'pie',
      radius: ['45%', '70%'],
      center: ['50%', '50%'],
      avoidLabelOverlap: true,
      itemStyle: {
        borderRadius: 4,
        borderColor: bg2,
        borderWidth: 2
      },
      label: {
        show: true,
        formatter: '{b}\n{c} ({d}%)',
        color: ink,
        fontSize: 12,
        fontWeight: 600
      },
      labelLine: {
        lineStyle: { color: rule }
      },
      emphasis: {
        itemStyle: { shadowBlur: 6, shadowColor: 'rgba(0,0,0,0.15)' }
      },
      data: [
        { value: 607 + 460, name: '结构关系\n(has_definition + has_variant)' },
        { value: 141 + 112 + 91 + 58 + 41 + 40 + 34 + 28 + 25 + 17 + 16 + 11 + 11 + 11 + 3 + 3, name: '语义关系\n(16 种类型)' }
      ]
    }],
    animation: false
  });
  window.addEventListener('resize', function() { chart2.resize(); });

  // --- Chart 3: Gap Types Distribution ---
  var chart3 = echarts.init(document.getElementById('chart-gap-types'), null, { renderer: 'svg' });
  chart3.setOption({
    tooltip: {
      trigger: 'axis',
      axisPointer: { type: 'shadow' },
      formatter: function(params) {
        var p = params[0];
        var total = 830;
        return p.name + '<br/>数量: ' + p.value + '<br/>占比: ' + (p.value / total * 100).toFixed(1) + '%';
      },
      appendToBody: true
    },
    grid: {
      left: '3%',
      right: '4%',
      bottom: '3%',
      containLabel: true
    },
    xAxis: {
      type: 'category',
      data: ['连接度过低\n(low_connectivity)', '缺失别名\n(missing_variant)', '缺少语义关系\n(no_semantic_relations)', '缺失定义\n(missing_definition)', '孤立实体\n(orphan_entity)'],
      axisLabel: {
        color: muted,
        fontSize: 11,
        fontWeight: 600
      },
      axisLine: { lineStyle: { color: rule } },
      axisTick: { show: false }
    },
    yAxis: {
      type: 'value',
      axisLabel: { color: muted },
      axisLine: { show: false },
      axisTick: { show: false },
      splitLine: { lineStyle: { color: rule, type: 'dashed' } }
    },
    series: [{
      type: 'bar',
      barWidth: '50%',
      itemStyle: {
        borderRadius: [4, 4, 0, 0],
        color: function(params) {
          var colors = [amber, amber, accent, red, red];
          return colors[params.dataIndex] || accent;
        }
      },
      label: {
        show: true,
        position: 'top',
        color: ink,
        fontWeight: 600,
        fontSize: 12
      },
      emphasis: {
        itemStyle: { shadowBlur: 6, shadowColor: 'rgba(0,0,0,0.12)' }
      },
      data: [310, 213, 179, 65, 63]
    }],
    animation: false
  });
  window.addEventListener('resize', function() { chart3.resize(); });
})();