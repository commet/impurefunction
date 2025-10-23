"""상태 관리 시스템"""

import asyncio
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


class StateManager:
    """
    Stress Level과 Boss Alert Level을 관리하는 핵심 클래스

    스레드 세이프한 상태 관리를 위해 asyncio.Lock을 사용합니다.
    백그라운드 태스크를 통해 자동으로 상태를 업데이트합니다.

    Attributes:
        stress_level (int): 현재 스트레스 레벨 (0-100)
        boss_alert_level (int): 현재 보스 경계도 (0-5)
        boss_alertness (int): 휴식 시 보스가 눈치챌 확률 (0-100%)
        boss_alertness_cooldown (int): 보스 경계도 감소 주기 (초)
    """

    def __init__(self, boss_alertness: int, boss_alertness_cooldown: int):
        """
        StateManager 초기화

        Args:
            boss_alertness: Boss가 휴식을 눈치챌 확률 (0-100)
            boss_alertness_cooldown: Boss Alert Level 감소 주기 (초)
        """
        self.stress_level = 50
        self.boss_alert_level = 0
        self.boss_alertness = boss_alertness
        self.boss_alertness_cooldown = boss_alertness_cooldown

        self.lock = asyncio.Lock()
        self.last_cooldown_time = time.time()

        # 백그라운드 태스크 시작
        self._stress_task = None
        self._boss_task = None

        logger.info("state_manager_initialized",
                   boss_alertness=boss_alertness,
                   cooldown=boss_alertness_cooldown)

    def start_monitoring(self):
        """백그라운드 모니터링 시작"""
        self._stress_task = asyncio.create_task(self._stress_monitor())
        self._boss_task = asyncio.create_task(self._boss_monitor())
        logger.info("background_monitoring_started")

    async def _stress_monitor(self):
        """1분마다 스트레스 자동 증가"""
        while True:
            try:
                await asyncio.sleep(60)  # 1분
                async with self.lock:
                    old_stress = self.stress_level
                    self.stress_level = min(100, self.stress_level + 1)

                    logger.debug("stress_auto_increment",
                               old_stress=old_stress,
                               new_stress=self.stress_level)
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error("stress_monitor_error", error=str(e))

    async def _boss_monitor(self):
        """cooldown마다 Boss Alert Level 감소"""
        while True:
            try:
                await asyncio.sleep(self.boss_alertness_cooldown)
                async with self.lock:
                    old_alert = self.boss_alert_level
                    self.boss_alert_level = max(0, self.boss_alert_level - 1)
                    self.last_cooldown_time = time.time()

                    logger.debug("boss_alert_cooldown",
                               old_alert=old_alert,
                               new_alert=self.boss_alert_level)
            except asyncio.CancelledError:
                break
            except Exception as e:
                logger.error("boss_monitor_error", error=str(e))

    async def reduce_stress(self, amount: int) -> int:
        """
        스트레스 감소

        Args:
            amount: 감소시킬 스트레스 양

        Returns:
            int: 실제 감소된 양
        """
        async with self.lock:
            old_stress = self.stress_level
            self.stress_level = max(0, self.stress_level - amount)
            actual_reduction = old_stress - self.stress_level

            # Boss Alert 증가 확률 체크
            if random.randint(1, 100) <= self.boss_alertness:
                self.boss_alert_level = min(5, self.boss_alert_level + 1)
                logger.info("boss_noticed_break",
                          boss_alert_level=self.boss_alert_level)

            logger.info("stress_reduced",
                       amount=actual_reduction,
                       stress_level=self.stress_level,
                       boss_alert_level=self.boss_alert_level)

            return actual_reduction

    async def increase_boss_alert(self, amount: int = 1):
        """Boss Alert Level 증가"""
        async with self.lock:
            self.boss_alert_level = min(5, self.boss_alert_level + amount)

    async def decrease_boss_alert(self, amount: int = 1):
        """Boss Alert Level 감소 (특별 도구용)"""
        async with self.lock:
            self.boss_alert_level = max(0, self.boss_alert_level - amount)

    async def reset_stress(self):
        """스트레스 완전 초기화 (퇴근 도구용)"""
        async with self.lock:
            self.stress_level = 0
            logger.info("stress_reset", stress_level=0)

    def should_delay(self) -> bool:
        """20초 지연이 필요한지 확인"""
        return self.boss_alert_level >= 5

    async def get_status(self) -> Dict[str, int]:
        """현재 상태 반환 (스레드 세이프)"""
        async with self.lock:
            return {
                "stress_level": self.stress_level,
                "boss_alert_level": self.boss_alert_level
            }

    async def shutdown(self):
        """백그라운드 태스크 종료"""
        if self._stress_task:
            self._stress_task.cancel()
        if self._boss_task:
            self._boss_task.cancel()
        logger.info("state_manager_shutdown")
