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
