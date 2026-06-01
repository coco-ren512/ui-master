# Pencil Operation Recipes

本文件给最小可用操作示例。实际生成时必须按当前 `.pen` schema 和组件库节点 id 调整。

## 创建画板

```javascript
board=I(document,{type:"frame",name:"Home - Variant A - Default",layout:"vertical",gap:16,padding:24,width:390,height:844,fill:"#FFFFFF"})
title=I(board,{type:"text",content:"Home - Variant A",fontSize:12,textColor:"#6B7280"})
```

## 创建 hero card

```javascript
hero=I(board,{type:"frame",name:"Hero",layout:"vertical",gap:12,padding:20,width:"fill_container",cornerRadius:24,fill:"#F5F7FB"})
eyebrow=I(hero,{type:"text",content:"Today",fontSize:13,textColor:"#6B7280"})
headline=I(hero,{type:"text",content:"You are on track",fontSize:28,fontWeight:"semibold",textColor:"#111827"})
metric=I(hero,{type:"text",content:"82%",fontSize:44,fontWeight:"bold",textColor:"#2563EB"})
```

## 创建卡片组

```javascript
grid=I(board,{type:"frame",name:"Card Grid",layout:"vertical",gap:12,width:"fill_container"})
row1=I(grid,{type:"frame",layout:"horizontal",gap:12,width:"fill_container"})
card1=I(row1,{type:"frame",layout:"vertical",gap:8,padding:16,width:"fill_container",height:112,cornerRadius:20,fill:"#FFFFFF",strokeColor:"#E5E7EB",strokeThickness:1})
card1Label=I(card1,{type:"text",content:"Sleep",fontSize:13,textColor:"#6B7280"})
card1Value=I(card1,{type:"text",content:"7h 20m",fontSize:24,fontWeight:"semibold",textColor:"#111827"})
```

## 创建列表区

```javascript
list=I(board,{type:"frame",name:"Activity Feed",layout:"vertical",gap:8,width:"fill_container"})
item=I(list,{type:"frame",layout:"horizontal",gap:12,padding:14,width:"fill_container",cornerRadius:16,fill:"#FFFFFF"})
dot=I(item,{type:"ellipse",width:10,height:10,fill:"#22C55E"})
copy=I(item,{type:"text",content:"Morning check-in completed",fontSize:15,textColor:"#111827"})
```

## 创建底部 tab bar

```javascript
tabs=I(board,{type:"frame",name:"Tab Bar",layout:"horizontal",gap:8,padding:10,width:"fill_container",height:72,cornerRadius:24,fill:"#FFFFFF",strokeColor:"#E5E7EB",strokeThickness:1})
tab1=I(tabs,{type:"text",content:"Home",fontSize:12,fontWeight:"semibold",textColor:"#2563EB",width:"fill_container"})
tab2=I(tabs,{type:"text",content:"Stats",fontSize:12,textColor:"#6B7280",width:"fill_container"})
tab3=I(tabs,{type:"text",content:"Settings",fontSize:12,textColor:"#6B7280",width:"fill_container"})
```

## 应用 token

优先使用变量：

```javascript
U("nodeId",{fill:"$color.surface.primary",cornerRadius:"$radius.card.lg"})
```

若当前文件未建立变量，可先用实际值生成，再用 `search_all_unique_properties` 回查，并在报告里标记 token 映射。

## 复制画板做状态变体

```javascript
empty=C("defaultBoardId",document,{name:"Home - Variant A - Empty",positionDirection:"right",positionPadding:80})
R(empty+"/dataCard",{type:"ref",ref:"EmptyStateComp",width:"fill_container"})
U(empty+"/ctaLabel",{content:"Start first record"})
```

复制后不要直接更新原节点 id 的子节点；复制节点会生成新 id，应使用 copy 操作的 `descendants` 或实际返回 id。

## Save 协议（重要）

⚠️ `batch_design` 调用返回 success **不等于落盘**——Pencil MCP 写入是 in-memory，需显式 save。空壳 .pen 通常 42B；落盘后 ≥ 50K。

### 何时 save
- 每个 workflow 段（段 1 tokens 落定 / 段 2 出图完成 / 段 3 素材占位）结束后
- 每连续 10 批 `batch_design` 之后
- 整个 workflow 收口前必须 save

### Save 方式（按可用性优先级）
1. 如果 Pencil MCP 提供 save 命令 → 用 MCP save
2. 否则：在报告里 prompt 用户在 Pencil app 里 `Cmd+S`，**等用户确认后再继续**
3. Save 后立即验证文件大小：`ls -la <path>.pen`；> 50K 才算成功；仍 42B → 保存失败，停下报告

### iterate-screens 收口验收
- Workflow 结束前最后一步：报告 .pen 文件路径 + 实际字节数
- 字节数 ≤ 42B（空壳）→ self-check 不通过，必须重 save 后才能交付报告
