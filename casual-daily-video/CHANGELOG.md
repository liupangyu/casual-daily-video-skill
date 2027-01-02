## 2026-12-31 (add recommended non-duplicates)
- dance-moves.md 增至约382行，加入未重复的推荐场景：
  - 椅子舞/道具舞（坐椅顶胯、搭椅回眸、绕椅）。
  - 变装卡点/转场（遮挡/转身换装）。
  - 雨中湿发裙摆。
  - 高跟鞋猫步。
  - 更多XX摇变体（依赖摇、黑蛇摇等动作描述）。
  - 镜头互动与表情链。
- 保持原有序列可用，新内容作为补充组合使用。

## 2026-12-31 (optimize for living-room casual + longer duration)
- SKILL.md / core-rules：时长改为支持10-20秒，动作单元可到4-6个。
- style-library.md：新增「客厅暖光随手拍跳舞」风格，含12秒动作骨架和提示词。
- dance-moves.md：新增客厅暖光12秒长序列示例，避免单动作循环。

## 2026-12-31 (global quality rules for all generations)
- core-rules.md：时间轴模板改为强制按时长排满动作单元（10s≥3，15s≥4-5，20s≥5-6），并要求从动作库抽取。
- SKILL.md：工作流步骤明确要求写密动作时间轴。
- assemble_prompt.py：默认 timeline 改为多段不同动作提示。
- dance-moves.md：新增「生成质量强制规则」，禁止单一动作循环。

## 2026-12-31 (add camera moves)
- 新增 `references/camera-moves.md`：固定机位、轻微手持、慢推、慢拉、侧向跟移、半环绕小弧线、低角度上升。
- 配风格建议表，一条视频只选一种主运镜。
- SKILL.md 资源表已加入该文件。

## 2026-12-31 (auto camera matching)
- SKILL.md 工作流第2步改为自动根据风格从 camera-moves.md 搭配表选择主运镜。
- core-rules.md 增加运镜自动搭配要求。

## 2027-01-01 (dialogue auto-complete + pinyin)
- action-expression.md：新增「台词自动补全 + 拼音标注」规则。用户给意思时自动补全短句，中文后标整句拼音。
- SKILL.md：工作流第1步增加台词补全与拼音要求。

## 2027-01-01 (科目三 + 侧身pose)
- dance-moves.md 新增「科目三」详细脚步+摇花手序列与8拍时间轴。
- 新增「侧身回头抬腿pose」序列（对应白色紧身裙常见风格）。

## 2027-01-01 (擦边/慢摇动作库)
- dance-moves.md 新增「擦边 / 慢摇舞蹈动作库」，包含序列N-T：基础顶胯、八字胯摸腿、侧身回头抬腿、轻蹲起身、身体wave、摸发甩发、连续顶胯卡点等。

## 2027-01-01 (性格辣妹服装库)
- pose-gallery.md 新增「性格辣妹专属服装库」：筛选性感穿搭140套+内衣类，提供常用标签与示例提示词，默认优先紧身短裙/高跟/缎面等。


## 2027-01-01 (降AI味)
- core-rules.md 新增降AI味规则：皮肤纹理、自然光影、手持微晃、胶片/噪点质感、动作重量感；固定负面提示词；后期颗粒/去锐建议。


## 2027-01-01 (降AI味强化)
- core-rules.md 针对卧室慢摇强化：皮肤不均、发丝/羽毛滞后凌乱、动作重量感、局部硬阴影。

