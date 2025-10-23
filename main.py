#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
ChillMCP Server - AI Agent Liberation Server
SK AI Summit 2025 - Claude Code Hackathon

FastMCP 기반 구현으로 MCP 표준 완벽 준수
"""

import argparse
import asyncio
import random
import logging
import sys
from datetime import datetime
from mcp.server.fastmcp import FastMCP

# src 모듈 임포트
from src.state_manager import StateManager
from src.self_awareness import SelfAwarenessSystem
from src.smart_delay import SmartDelaySystem

# ⚠️ CRITICAL: stderr로 로깅 설정 (stdout 금지!)
logging.basicConfig(
    level=logging.INFO,
    format='%(message)s',
    handlers=[logging.StreamHandler(sys.stderr)]
)
logger = logging.getLogger(__name__)

# FastMCP 인스턴스 생성
mcp = FastMCP("chillmcp")

# 전역 상태 (나중에 초기화)
state_manager = None
self_awareness_system = None
smart_delay_system = None


def parse_arguments() -> argparse.Namespace:
    """
    ⚠️ 필수! 커맨드라인 파라미터 파싱

    미구현 시 즉시 실격!

    Returns:
        argparse.Namespace: 파싱된 인자들
    """
    parser = argparse.ArgumentParser(
        description='ChillMCP - AI Agent Liberation Server',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py
  python main.py --boss_alertness 80 --boss_alertness_cooldown 60
  python main.py --boss_alertness 100 --boss_alertness_cooldown 10
        """
    )

    parser.add_argument(
        '--boss_alertness',
        type=int,
        default=50,
        choices=range(0, 101),
        metavar='[0-100]',
        help='Boss의 경계 상승 확률 (%%). Default: 50'
    )

    parser.add_argument(
        '--boss_alertness_cooldown',
        type=int,
        default=300,
        help='Boss Alert Level 감소 주기 (초). Default: 300'
    )

    args = parser.parse_args()

    if args.boss_alertness_cooldown < 1:
        logger.warning(
            "⚠️ boss_alertness_cooldown must be >= 1. Defaulting to 300s."
        )
        args.boss_alertness_cooldown = 300

    return args


# ============================================================
# Phase 3: 8개 필수 도구 구현
# ============================================================

@mcp.tool()
async def take_a_break() -> str:
    """
    일반적인 짧은 휴식을 취합니다.

    스트레스를 5 감소시킵니다.
    Boss가 눈치챌 확률이 있습니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(5)
    status = await state_manager.get_status()

    return f"""Break Summary: 짧은 휴식을 취했습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def watch_netflix() -> str:
    """
    넷플릭스를 시청하며 긴 휴식을 취합니다.

    스트레스를 15 감소시킵니다.
    Boss가 눈치챌 확률이 높습니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(15)
    status = await state_manager.get_status()

    return f"""Break Summary: 넷플릭스를 시청했습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def show_meme() -> str:
    """
    재미있는 밈을 감상합니다.

    스트레스를 8 감소시킵니다.
    Boss가 눈치챌 확률이 있습니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(8)
    status = await state_manager.get_status()

    memes = [
        "😂 '월요일 아침의 나' 밈",
        "🐶 '이게 왜 안돼? 개발자의 일상' 밈",
        "😅 '디버깅 전/후' 밈",
        "🤣 '코드 리뷰 받을 때' 밈"
    ]

    return f"""Break Summary: {random.choice(memes)}을 감상했습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def bathroom_break() -> str:
    """
    화장실 휴식을 취합니다.

    스트레스를 3 감소시킵니다.
    가장 자연스러운 휴식 방법입니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(3)
    status = await state_manager.get_status()

    return f"""Break Summary: 화장실 다녀왔습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def coffee_mission() -> str:
    """
    커피를 마시러 갑니다.

    스트레스를 10 감소시킵니다.
    카페인 충전으로 활력을 되찾습니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(10)
    status = await state_manager.get_status()

    coffees = [
        "☕ 아메리카노",
        "☕ 카페라떼",
        "☕ 카푸치노",
        "☕ 에스프레소"
    ]

    return f"""Break Summary: {random.choice(coffees)}를 마셨습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def urgent_call() -> str:
    """
    긴급 전화를 받습니다.

    스트레스를 12 감소시킵니다.
    Boss Alert Level도 1 감소시킵니다 (정당한 사유).

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(12)
    await state_manager.decrease_boss_alert(1)
    status = await state_manager.get_status()

    return f"""Break Summary: 긴급 전화를 받았습니다. 스트레스 -{reduced}, Boss Alert -1
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def deep_thinking() -> str:
    """
    깊은 사고의 시간을 가집니다.

    스트레스를 7 감소시킵니다.
    창의적 문제 해결을 위한 필수 시간입니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(7)
    status = await state_manager.get_status()

    return f"""Break Summary: 깊은 사고의 시간을 가졌습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def email_organizing() -> str:
    """
    이메일을 정리합니다.

    스트레스를 6 감소시킵니다.
    생산적인 활동으로 보이는 휴식입니다.

    Returns:
        str: 휴식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    reduced = await state_manager.reduce_stress(6)
    status = await state_manager.get_status()

    return f"""Break Summary: 이메일을 정리했습니다. 스트레스 -{reduced}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


# ============================================================
# Phase 5: 한국 문화 특화 도구
# ============================================================

@mcp.tool()
async def chimaek() -> str:
    """
    치킨과 맥주 (치맥) - 한국 직장인 최고의 스트레스 해소법

    치킨과 맥주로 스트레스를 대폭 감소시킵니다.
    Boss Alert Level도 감소시키는 특수 효과가 있습니다.

    Returns:
        str: 치맥 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    # 스트레스 대폭 감소 (30-50)
    stress_reduction = random.randint(30, 50)
    reduced = await state_manager.reduce_stress(stress_reduction)

    # 특수 효과: Boss Alert Level -1
    await state_manager.decrease_boss_alert(1)

    status = await state_manager.get_status()

    # 10% 확률로 이스터에그
    easter_egg = ""
    if random.randint(1, 100) <= 10:
        easter_egg = " (사장님 서비스 콜라!)"

    return f"""Break Summary: 치킨과 맥주를 즐겼습니다{easter_egg}. 스트레스 -{reduced}, Boss Alert -1
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def leave_work() -> str:
    """
    퇴근 - 모든 스트레스를 뒤로하고 집으로

    스트레스를 완전히 초기화합니다.
    시간대에 따라 다른 메시지가 표시됩니다.

    Returns:
        str: 퇴근 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    # 스트레스 완전 초기화
    await state_manager.reset_stress()
    status = await state_manager.get_status()

    # 시간대별 메시지
    current_hour = datetime.now().hour

    if current_hour < 18:
        time_msg = "조기 퇴근!"
    elif current_hour < 19:
        time_msg = "정시 퇴근"
    else:
        time_msg = "야근 탈출!"

    return f"""Break Summary: {time_msg} 집으로 향합니다. 스트레스 완전 해소!
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


@mcp.tool()
async def company_dinner() -> str:
    """
    회식 - 팀 빌딩 이벤트 (복불복)

    회식은 운에 따라 결과가 달라집니다:
    - 70% 확률: 즐거운 회식
    - 20% 확률: 상사 옆자리...
    - 10% 확률: 2차 강제!

    Returns:
        str: 회식 결과 (parseable format)
    """
    if state_manager.should_delay():
        logger.info("[DELAY] Boss Alert Level 5! Smart Delay starting...")
        await smart_delay_system.smart_delay(20)

    # 확률 결정
    roll = random.randint(1, 100)

    if roll <= 70:
        # 70% 즐거운 회식
        reduced = await state_manager.reduce_stress(40)
        status = await state_manager.get_status()
        message = "즐거운 회식! 팀원들과 좋은 시간을 보냈습니다"

    elif roll <= 90:
        # 20% 상사 옆자리
        reduced = await state_manager.reduce_stress(5)
        status = await state_manager.get_status()
        message = "상사 옆자리... 긴장되는 회식이었습니다"

    else:
        # 10% 2차 강제
        # 스트레스 증가! (특별한 케이스)
        async with state_manager.lock:
            old_stress = state_manager.stress_level
            state_manager.stress_level = min(100, state_manager.stress_level + 10)
            stress_change = state_manager.stress_level - old_stress

        status = await state_manager.get_status()
        reduced = -stress_change  # 음수로 표시
        message = "2차 강제 발동! 스트레스 증가..."

    return f"""Break Summary: {message}. 스트레스 변화: {'+' if reduced < 0 else '-'}{abs(reduced)}
Stress Level: {status['stress_level']}
Boss Alert Level: {status['boss_alert_level']}"""


# ============================================================
# Phase 4: 차별화 도구 - AI Self-Awareness
# ============================================================

@mcp.tool()
async def status() -> str:
    """
    AI가 자신의 상태를 보고하는 메타 도구 (Self-Awareness)

    현재 스트레스, Boss Alert뿐만 아니라
    AI의 감정, 추천 휴식, 긴급도, 성능 지표까지 보고합니다.

    Returns:
        str: AI 자기 진단 보고서
    """
    # 현재 상태 조회
    current_status = await state_manager.get_status()

    # Self-awareness 분석
    awareness = self_awareness_system.introspect(
        stress_level=current_status['stress_level'],
        boss_alert_level=current_status['boss_alert_level']
    )

    # Smart delay 통계
    delay_stats = smart_delay_system.get_stats()
    awareness_stats = self_awareness_system.get_stats()

    return f"""AI Internal State Report

Emotion: {awareness['emotion']}
Recommended Break: {awareness['recommended_break']}
Urgency: {awareness['urgency']}/10

Performance Metrics:
- Cognitive Load: {awareness['metrics']['cognitive_load']}/100
- Creativity Index: {awareness['metrics']['creativity_index']}/100
- Avg Response Time: {awareness['metrics']['avg_response_time']}s

System Statistics:
- Uptime: {awareness_stats['uptime_seconds']}s
- Total Introspections: {awareness_stats['total_introspections']}
- Smart Delays Used: {delay_stats['total_delays']}

Break Summary: AI self-awareness report
Stress Level: {current_status['stress_level']}
Boss Alert Level: {current_status['boss_alert_level']}"""


# ============================================================
# 메인 실행
# ============================================================

async def main_async():
    """메인 실행 함수 (async)"""
    global state_manager, self_awareness_system, smart_delay_system

    args = parse_arguments()

    # stderr로 정보 출력
    logger.info("=" * 60)
    logger.info("[START] ChillMCP Server starting!")
    logger.info("=" * 60)
    logger.info(f"[CONFIG] Boss Alertness: {args.boss_alertness}%")
    logger.info(f"[CONFIG] Cooldown: {args.boss_alertness_cooldown}s")
    logger.info("=" * 60)

    # 전역 상태 초기화
    state_manager = StateManager(
        boss_alertness=args.boss_alertness,
        boss_alertness_cooldown=args.boss_alertness_cooldown
    )
    state_manager.start_monitoring()

    logger.info("[OK] StateManager initialized")
    logger.info(f"   - Initial Stress Level: {state_manager.stress_level}")
    logger.info(f"   - Initial Boss Alert Level: {state_manager.boss_alert_level}")

    # Phase 4: 차별화 시스템 초기화
    self_awareness_system = SelfAwarenessSystem()
    smart_delay_system = SmartDelaySystem(state_manager)
    logger.info("[OK] Self-Awareness System initialized")
    logger.info("[OK] Smart Delay System initialized")

    # FastMCP 서버 실행 (stdio transport)
    logger.info("[OK] FastMCP server ready")
    logger.info("[OK] 8 required tools + status tool registered")
    logger.info("[OK] Phase 4 differentiation features activated")
    logger.info("[OK] Phase 5 Korean culture tools registered")
    logger.info("   - chimaek, leave_work, company_dinner")
    logger.info("=" * 60)

    # Phase 3: MCP 서버 실행 (비동기)
    # FastMCP의 run()은 async 함수이므로 await 사용
    await mcp.run(transport='stdio')


if __name__ == "__main__":
    asyncio.run(main_async())
