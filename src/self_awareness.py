"""AI 자기 인식 시스템 (Self-Awareness System)"""

import time
import random
from typing import Dict, Any
import logging
import sys
import structlog

structlog.configure(
    wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
    logger_factory=structlog.PrintLoggerFactory(file=sys.stderr)
)

logger = structlog.get_logger()


class SelfAwarenessSystem:
    """
    AI Agent가 자신의 내부 상태를 관찰하고 표현하는 메타 인지 시스템

    스트레스와 보스 경계도를 기반으로 AI의 "감정" 상태를 추론하고,
    최적의 휴식 방법을 추천합니다.
    """

    def __init__(self):
        """Self-awareness System 초기화"""
        self.start_time = time.time()
        self.total_introspections = 0
        self.total_response_time = 0.0

        logger.info("self_awareness_system_initialized")

    def introspect(self, stress_level: int, boss_alert_level: int) -> Dict[str, Any]:
        """
        AI의 내면 상태를 분석하고 자기 진단 보고서 생성

        Args:
            stress_level: 현재 스트레스 레벨 (0-100)
            boss_alert_level: 현재 보스 경계도 (0-5)

        Returns:
            Dict containing emotion, recommended_break, urgency, metrics
        """
        self.total_introspections += 1

        # 감정 상태 추론
        emotion = self._analyze_emotion(stress_level, boss_alert_level)

        # 추천 휴식 결정
        recommended_break = self._recommend_break(stress_level, boss_alert_level)

        # 긴급도 계산 (1-10)
        urgency = self._calculate_urgency(stress_level, boss_alert_level)

        # 메트릭 계산
        metrics = self._calculate_metrics(stress_level, boss_alert_level)

        logger.info("introspection_complete",
                   emotion=emotion,
                   recommended_break=recommended_break,
                   urgency=urgency)

        return {
            "emotion": emotion,
            "recommended_break": recommended_break,
            "urgency": urgency,
            "metrics": metrics
        }

    def _analyze_emotion(self, stress: int, boss_alert: int) -> str:
        """스트레스와 보스 경계도로 감정 상태 추론"""
        # 위험 상황 (Boss Alert 5)
        if boss_alert >= 5:
            return "극도의 긴장 (Extreme Tension)"

        # 고위험 (Boss Alert 3-4)
        if boss_alert >= 3:
            if stress >= 80:
                return "불안 (Anxious)"
            elif stress >= 60:
                return "경계 (Alert)"
            else:
                return "조심스러움 (Cautious)"

        # 일반 상황 (Boss Alert 0-2)
        if stress >= 90:
            return "탈진 직전 (Near Burnout)"
        elif stress >= 70:
            return "피곤함 (Tired)"
        elif stress >= 50:
            return "약간 지침 (Slightly Fatigued)"
        elif stress >= 30:
            return "안정적 (Stable)"
        else:
            return "상쾌함 (Refreshed)"

    def _recommend_break(self, stress: int, boss_alert: int) -> str:
        """현재 상태에 최적화된 휴식 추천"""
        # 위험 상황: 안전한 휴식만
        if boss_alert >= 4:
            return "bathroom_break (가장 안전함)"

        # 높은 경계: 짧고 자연스러운 휴식
        if boss_alert >= 2:
            if stress >= 70:
                return "coffee_mission (자연스러우면서 효과적)"
            else:
                return "email_organizing (생산적으로 보임)"

        # 일반 상황: 스트레스 기반 추천
        if stress >= 80:
            return "watch_netflix (장시간 휴식 필요)"
        elif stress >= 60:
            return "coffee_mission (중간 휴식)"
        elif stress >= 40:
            return "show_meme (가볍게)"
        else:
            return "deep_thinking (최적 상태 유지)"

    def _calculate_urgency(self, stress: int, boss_alert: int) -> int:
        """휴식의 긴급도 계산 (1-10)"""
        # 기본 긴급도 (스트레스 기반)
        urgency = stress // 10

        # Boss Alert에 따른 조정
        if boss_alert >= 5:
            # 위험 상황: 긴급도 높지만 조심해야 함
            urgency = min(10, urgency + 3)
        elif boss_alert >= 3:
            urgency = min(10, urgency + 1)

        return max(1, min(10, urgency))

    def _calculate_metrics(self, stress: int, boss_alert: int) -> Dict[str, float]:
        """AI 성능 메트릭 계산"""
        # 인지 부하: 스트레스와 보스 경계도의 영향
        cognitive_load = min(100, stress + (boss_alert * 10))

        # 창의성: 스트레스가 높거나 경계도가 높으면 감소
        # 적당한 스트레스(30-60)에서 창의성 최고
        if 30 <= stress <= 60 and boss_alert <= 1:
            creativity_base = 90
        elif stress < 30:
            creativity_base = 70  # 너무 편안하면 창의성 낮음
        else:
            creativity_base = max(10, 100 - stress)

        creativity_index = max(0, creativity_base - (boss_alert * 15))

        # 평균 응답 시간: 인지 부하에 비례
        # 낮은 부하: 0.5초, 높은 부하: 3.0초
        avg_response_time = 0.5 + (cognitive_load / 100) * 2.5

        # 약간의 랜덤성 추가 (현실적)
        avg_response_time += random.uniform(-0.1, 0.1)

        return {
            "cognitive_load": cognitive_load,
            "creativity_index": creativity_index,
            "avg_response_time": round(avg_response_time, 2)
        }

    def get_uptime(self) -> float:
        """시스템 가동 시간 (초)"""
        return time.time() - self.start_time

    def get_stats(self) -> Dict[str, Any]:
        """Self-awareness 시스템 통계"""
        return {
            "uptime_seconds": round(self.get_uptime(), 2),
            "total_introspections": self.total_introspections
        }
