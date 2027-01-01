#!/usr/bin/env python3
"""
assemble_prompt.py — 根据结构化参数组装日常/跳舞视频正向提示词。
用法：python3 assemble_prompt.py --params params.json
或直接调用 assemble(params_dict)

参数 mode:
  - "casual"（默认）：日常随手拍，负面词含「背景音乐」，正向严禁BGM
  - "dance"：跳舞视频，负面词去掉「背景音乐」，正向可写BGM描述
"""
import argparse
import json
import sys
from typing import Dict, Any

NEGATIVE_BASE = """字幕、标题、画面文字、水印、Logo、相机拍摄界面UI、状态栏按钮、贴纸文字、
第二个人、复制人物、第二张脸、多余手指、手指融合、手指数量错误、
脸部漂移、换脸、发型中途突变、服装中途突变、
磨皮、蜡像感、塑料皮肤、美颜滤镜、过度光滑皮肤、
棚拍打光、商业柔光、广告片质感、样板间背景、
慢动作、环绕运镜、摇臂升降、完美防抖、规律抖动、
摆拍、直视镜头表演、夸张演技、定格pose收尾、
旁白、罐头音效、乱码文字、画面闪烁"""

NEGATIVE_CASUAL_EXTRA = "背景音乐、"

DEFAULT_LOOK = """20-26岁年轻成年东亚女性，视觉年龄约24岁。小巧柔和鹅蛋脸，头包脸，额头饱满，太阳穴自然饱满，苹果肌自然，下颌线流畅柔和，下巴短小圆润不过尖，面部比例紧凑耐看，左右脸极轻微自然不对称。清亮偏大的长圆杏眼，深棕色虹膜纹理清晰，眼球湿润有自然角膜反光，自然双眼皮，卧蚕轻微饱满。自然平直眉，眉形干净。鼻梁高度适中、线条流畅，鼻头小巧自然，鼻翼不宽。唇形自然柔软，有真实唇纹，淡粉色唇色。皮肤白净细腻，保留真实纹理：脸颊鼻翼细微毛孔、轻微自然泛红、眼下少量真实暗沉，不磨皮不陶瓷肌。淡妆，清纯漂亮、灵动耐看，成年感明确，不幼态、不欧美化、不网红化。"""

def get_negative(mode: str) -> str:
    if mode == "dance":
        return NEGATIVE_BASE.strip()
    # casual default
    return (NEGATIVE_CASUAL_EXTRA + NEGATIVE_BASE).strip()

def assemble(params: Dict[str, Any]) -> Dict[str, str]:
    mode = params.get("mode", "casual").lower()
    if mode not in ("casual", "dance"):
        mode = "casual"

    duration = params.get("duration", "10")
    camera_relation = params.get("camera_relation", "男朋友随手拍下来存进自己相册")
    spacetime = params.get("spacetime", "1月某个工作日晚上九点多，一个普通老小区楼下")
    character = params.get("character", DEFAULT_LOOK)
    camera_person = params.get("camera_person", "画外熟人手持，全程不出画，主角看掌镜人不看镜头")
    lighting = params.get("lighting", "普通吸顶灯或窗外自然天光")
    background_objects = params.get("background_objects", "半杯喝剩的奶茶、缠在一起的充电线、茶几上的遥控器")
    background_activity = params.get("background_activity", "远处有人走过、窗外偶尔车声")
    skin_detail = params.get("skin_detail", "真实未修图皮肤质感、可见毛孔、发丝自然")
    flaws = params.get("flaws", "构图比人物动作慢半拍才跟上；前倾时自动对焦短暂拉风箱一次再合焦")
    sounds = params.get("sounds", "冰箱低鸣、窗外偶尔车声、衣料摩擦轻响")
    timeline = params.get("timeline", "0-3秒：起势（具体动作）。3-7秒：发展（不同动作）。7-10秒：收尾（再换一个动作，余势自然停止）。跳舞请求请替换为从动作库抽取的多段具体动作。")
    extra = params.get("extra", "")
    bgm = params.get("bgm", "")  # 跳舞时可选：如「快节奏流行电子120-140BPM，无前奏直接进副歌」

    # 声音与BGM处理
    if mode == "dance":
        sound_line = f"现场原声收音：{sounds}。"
        if bgm:
            sound_line += f" 背景音乐：{bgm}。"
        else:
            sound_line += " 按舞蹈风格配BGM，动作卡重拍。"
        forbid_bgm = ""
    else:
        sound_line = f"现场原声收音：{sounds}。严禁背景音乐和旁白。"
        forbid_bgm = ""

    positive = f"""毫无防备的{duration}秒真实生活片段。竖屏9:16手机随手拍，像{camera_relation}的日常视频，极高现场感与纪实感。
{spacetime}。
{character}
{camera_person}。
{lighting}。{background_objects}。{background_activity}。
{skin_detail}。
{flaws}。严禁摆拍、严禁看镜头表演、严禁戏剧化或广告式演技。
{sound_line}
{timeline}
自然运动，普通手机曝光，严禁慢动作、字幕、标题、Logo、相机界面UI。{extra}"""

    return {
        "positive": positive.strip(),
        "negative": get_negative(mode),
        "mode": mode
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--params", help="JSON file with parameters")
    parser.add_argument("--stdin", action="store_true", help="Read JSON from stdin")
    args = parser.parse_args()

    if args.params:
        with open(args.params) as f:
            params = json.load(f)
    elif args.stdin or not sys.stdin.isatty():
        params = json.load(sys.stdin)
    else:
        print("Provide --params file or pipe JSON to stdin", file=sys.stderr)
        sys.exit(1)

    result = assemble(params)
    print(json.dumps(result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
