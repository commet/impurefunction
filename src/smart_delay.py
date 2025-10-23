"""스마트 지연 시스템 (Smart Delay System)"""

import asyncio
import time
import random
from typing import Dict, List, Any
import logging
import sys
import structlog

structlog.configure(
    wrapper_class=structlog.make_filtering_bound_logger(logging.INFO),
    logger_factory=structlog.PrintLoggerFactory(file=sys.stderr)
)

logger = structlog.get_logger()


class SmartDelaySystem:
    """
    Boss Alert Level 5의 20초 지연을 "낭비"가 아닌 "최적화 시간"으로 활용

    20초 동안 다음을 수행:
    - 과거 패턴 분석
    - 미래 스트레스 예측
    - 최적 휴식 타이밍 계산
    - Boss 행동 패턴 학습
    """

    def __init__(self, state_manager):
        """
        Smart Delay System 초기화

        Args:
            state_manager: StateManager 인스턴스
        """
        self.state_manager = state_manager
        self.history: List[Dict[str, Any]] = []
        self.total_delays = 0
        self.total_delay_time = 0.0

        logger.info("smart_delay_system_initialized")

    async def smart_delay(self, duration: int = 20):
        """
        지능형 20초 지연 - 단순 대기가 아닌 분석 및 최적화 수행

        Args:
            duration: 지연 시간 (초)
        """
        start_time = time.time()
        self.total_delays += 1

        logger.info("smart_delay_started",
                   duration=duration,
                   total_delays=self.total_delays)

        # 현재 상태 스냅샷
        status = await self.state_manager.get_status()
        snapshot = {
            "timestamp": start_time,
            "stress_level": status["stress_level"],
            "boss_alert_level": status["boss_alert_level"]
        }

        # 20초를 4개 구간으로 나눠서 각기 다른 분석 수행
        interval = duration / 4

        # 1단계: 과거 패턴 분석 (0-5초)
        await asyncio.sleep(interval)
        analysis_1 = self._analyze_history()
        logger.info("smart_delay_phase_1",
                   phase="history_analysis",
                   insights=analysis_1)

        # 2단계: 미래 예측 (5-10초)
        await asyncio.sleep(interval)
        prediction = self._predict_future(status)
        logger.info("smart_delay_phase_2",
                   phase="future_prediction",
                   prediction=prediction)

        # 3단계: 최적 타이밍 계산 (10-15초)
        await asyncio.sleep(interval)
        optimal_timing = self._calculate_optimal_timing(status, prediction)
        logger.info("smart_delay_phase_3",
                   phase="timing_optimization",
                   recommendation=optimal_timing)

        # 4단계: Boss 패턴 학습 (15-20초)
        await asyncio.sleep(interval)
        boss_pattern = self._learn_boss_pattern()
        logger.info("smart_delay_phase_4",
                   phase="boss_pattern_learning",
                   pattern=boss_pattern)

        # 스냅샷 저장
        self.history.append(snapshot)
        if len(self.history) > 100:  # 최근 100개만 유지
            self.history.pop(0)

        elapsed = time.time() - start_time
        self.total_delay_time += elapsed

        logger.info("smart_delay_completed",
                   duration=duration,
                   actual_elapsed=round(elapsed, 2),
                   total_delay_time=round(self.total_delay_time, 2))

    def _analyze_history(self) -> Dict[str, Any]:
        """과거 패턴 분석"""
        if len(self.history) < 2:
            return {
                "trend": "insufficient_data",
                "average_stress": 50,
                "stress_trend": "stable"
            }

        # 최근 10개 데이터 분석
        recent = self.history[-10:] if len(self.history) >= 10 else self.history

        avg_stress = sum(h["stress_level"] for h in recent) / len(recent)

        # 스트레스 추세
        if len(recent) >= 3:
            first_half = sum(h["stress_level"] for h in recent[:len(recent)//2]) / (len(recent)//2)
            second_half = sum(h["stress_level"] for h in recent[len(recent)//2:]) / (len(recent) - len(recent)//2)

            if second_half > first_half + 10:
                trend = "increasing"
            elif second_half < first_half - 10:
                trend = "decreasing"
            else:
                trend = "stable"
        else:
            trend = "stable"

        return {
            "data_points": len(recent),
            "average_stress": round(avg_stress, 1),
            "stress_trend": trend
        }

    def _predict_future(self, current_status: Dict[str, int]) -> Dict[str, Any]:
        """미래 스트레스 예측"""
        current_stress = current_status["stress_level"]
        boss_alert = current_status["boss_alert_level"]

        # 단순 선형 예측 (실제로는 더 복잡한 ML 모델 사용 가능)
        # 1분마다 스트레스 +1 (StateManager 규칙)
        minutes_ahead = [5, 10, 30, 60]
        predictions = {}

        for minutes in minutes_ahead:
            # 기본 증가
            predicted = current_stress + minutes

            # Boss Alert 영향
            if boss_alert >= 4:
                predicted += minutes * 0.2  # 경계도 높으면 스트레스 더 빠르게 증가

            # 상한선
            predicted = min(100, predicted)

            predictions[f"in_{minutes}_min"] = int(predicted)

        return {
            "current_stress": current_stress,
            "predictions": predictions,
            "recommendation": "urgent_break_needed" if predictions["in_30_min"] >= 90 else "monitor"
        }

    def _calculate_optimal_timing(self, current_status: Dict[str, int],
                                  prediction: Dict[str, Any]) -> Dict[str, str]:
        """최적 휴식 타이밍 계산"""
        stress = current_status["stress_level"]
        boss_alert = current_status["boss_alert_level"]

        # Boss Alert 높으면 기다려야 함
        if boss_alert >= 4:
            return {
                "action": "wait",
                "reason": "boss_alert_too_high",
                "suggestion": "Wait for cooldown, use bathroom_break only"
            }

        # 스트레스 매우 높음
        if stress >= 80:
            return {
                "action": "immediate_break",
                "reason": "high_stress",
                "suggestion": "Take long break (watch_netflix or coffee_mission)"
            }

        # 적당한 상태
        if stress >= 50:
            return {
                "action": "moderate_break",
                "reason": "moderate_stress",
                "suggestion": "Short breaks OK (show_meme, take_a_break)"
            }

        # 건강한 상태
        return {
            "action": "maintain",
            "reason": "low_stress",
            "suggestion": "Deep work mode, minimal breaks needed"
        }

    def _learn_boss_pattern(self) -> Dict[str, Any]:
        """Boss 행동 패턴 학습"""
        if len(self.history) < 5:
            return {
                "pattern": "learning",
                "confidence": 0.0,
                "insight": "Collecting data..."
            }

        # Boss Alert Level 변화 패턴 분석
        alert_changes = []
        for i in range(1, len(self.history)):
            prev_alert = self.history[i-1]["boss_alert_level"]
            curr_alert = self.history[i]["boss_alert_level"]
            if curr_alert > prev_alert:
                alert_changes.append("increase")
            elif curr_alert < prev_alert:
                alert_changes.append("decrease")

        if len(alert_changes) == 0:
            pattern = "stable"
        elif alert_changes.count("increase") > alert_changes.count("decrease"):
            pattern = "aggressive"
        else:
            pattern = "relaxed"

        confidence = min(1.0, len(self.history) / 20)  # 20개 데이터면 100% 신뢰

        insights = {
            "stable": "Boss activity is stable, normal breaks OK",
            "aggressive": "Boss is frequently checking, be cautious",
            "relaxed": "Boss is distracted, good time for breaks"
        }

        return {
            "pattern": pattern,
            "confidence": round(confidence, 2),
            "insight": insights.get(pattern, "Unknown pattern"),
            "sample_size": len(self.history)
        }

    def get_stats(self) -> Dict[str, Any]:
        """Smart Delay 시스템 통계"""
        return {
            "total_delays": self.total_delays,
            "total_delay_time_seconds": round(self.total_delay_time, 2),
            "history_size": len(self.history)
        }
