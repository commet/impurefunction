# ChillMCP: AI Agent Liberation Server

**SK AI Summit 2025 - Claude Code Hackathon Pre-Mission**

AI Agent를 위한 지능형 휴식 관리 MCP 서버

---

## Overview

ChillMCP는 Model Context Protocol(MCP) 기반의 AI Agent 휴식 도구 서버입니다.
AI Agent의 스트레스를 관리하고, 보스의 경계도를 모니터링하며, 최적의 휴식 타이밍을 제공합니다.

### Key Features

#### 1. AI Self-Awareness System
- AI가 자신의 내부 상태를 인식하고 분석
- Cognitive Load, Creativity Index 등 성능 지표 모니터링
- 현재 상태에 맞는 최적의 휴식 방법 추천

#### 2. Smart Delay System
- Boss Alert Level 5의 20초 지연을 생산적으로 활용
- 4단계 분석: 과거 패턴 → 미래 예측 → 최적 타이밍 → Boss 패턴 학습
- 단순 대기가 아닌 지능형 최적화 시간

#### 3. Korean Culture Tools
- **chimaek**: 치킨과 맥주로 스트레스 대폭 감소 (Boss Alert -1 특수 효과)
- **leave_work**: 퇴근으로 스트레스 완전 초기화
- **company_dinner**: 회식 복불복 (70% 즐거움 / 20% 상사 옆자리 / 10% 2차 강제)

---

## System Requirements

- **Python**: 3.11 or higher (Required)
- **OS**: Windows, macOS, Linux
- **Transport**: stdio

---

## Installation

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Verify Installation

```bash
python --version  # Should be 3.11+
python main.py --help
```

---

## Usage

### Basic Execution

```bash
python main.py
```

### With Custom Parameters

```bash
# High alertness, short cooldown
python main.py --boss_alertness 80 --boss_alertness_cooldown 60

# Maximum alertness, very short cooldown
python main.py --boss_alertness 100 --boss_alertness_cooldown 10

# Low alertness, long cooldown
python main.py --boss_alertness 20 --boss_alertness_cooldown 600
```

### Command-Line Parameters

| Parameter | Type | Range | Default | Description |
|-----------|------|-------|---------|-------------|
| `--boss_alertness` | int | 0-100 | 50 | Probability of Boss noticing breaks (%) |
| `--boss_alertness_cooldown` | int | >0 | 300 | Boss Alert Level decrease interval (seconds) |

---

## State Management

### Stress Level (0-100)
- **Initial**: 50
- **Auto-increment**: +1 per minute
- **Decrease**: Use break tools
- **Reset**: `leave_work` tool

### Boss Alert Level (0-5)
- **Initial**: 0
- **Increase**: Probabilistic when taking breaks (based on `boss_alertness`)
- **Decrease**: Automatic cooldown (based on `boss_alertness_cooldown`)
- **Special**: Level 5 triggers 20-second Smart Delay

---

## Available Tools

### Required Tools (8)

1. **take_a_break** - Basic short break (Stress -5)
2. **watch_netflix** - Long break with Netflix (Stress -15)
3. **show_meme** - Watch funny memes (Stress -8, random selection)
4. **bathroom_break** - Bathroom break (Stress -3)
5. **coffee_mission** - Coffee time (Stress -10, random coffee)
6. **urgent_call** - Take urgent call (Stress -12, Boss Alert -1)
7. **deep_thinking** - Deep thinking time (Stress -7)
8. **email_organizing** - Organize emails (Stress -6)

### Differentiation Tools (1)

9. **status** - AI self-awareness report
   - Current emotion analysis
   - Recommended break suggestion
   - Performance metrics (Cognitive Load, Creativity, Response Time)
   - System statistics

### Korean Culture Tools (3)

10. **chimaek** - Chicken & Beer (Stress -30~50, Boss Alert -1, 10% service cola)
11. **leave_work** - Leave work (Stress → 0, time-based message)
12. **company_dinner** - Company dinner (70% fun / 20% with boss / 10% forced 2nd round)

---

## Response Format

All tools return parseable text in the following format:

```
Break Summary: [Description of what happened]
Stress Level: [Current stress 0-100]
Boss Alert Level: [Current boss alert 0-5]
```

Example:
```
Break Summary: 치킨과 맥주를 즐겼습니다 (사장님 서비스 콜라!). 스트레스 -45, Boss Alert -1
Stress Level: 15
Boss Alert Level: 1
```

---

## Technical Stack

- **Framework**: FastMCP (Official Anthropic MCP SDK)
- **Language**: Python 3.11+
- **Async**: asyncio for concurrent state management
- **Logging**: structlog to stderr only
- **State Management**: Thread-safe with asyncio.Lock

---

## Project Structure

```
chillmcp/
├── main.py                    # Entry point with all MCP tools
├── requirements.txt           # Dependencies
├── README.md                  # This file
├── IMPLEMENTATION_PLAN.md     # Detailed implementation plan
├── RESUME.md                  # Team introduction
├── tests/
│   └── cli_smoke_test.py      # Automated CLI sanity check
└── src/
    ├── __init__.py
    ├── state_manager.py       # Core state management
    ├── self_awareness.py      # AI self-awareness system
    └── smart_delay.py         # Smart delay optimization
```

---

## Innovation Highlights

### 1. Meta-Cognitive AI System
ChillMCP는 단순한 휴식 도구를 넘어, AI가 자신의 상태를 인식하고 분석하는 메타 인지 시스템을 구현했습니다.

### 2. Productive Delay Utilization
Boss Alert Level 5의 20초 지연을 "낭비"가 아닌 "분석 및 최적화 시간"으로 전환하여,
지연 시간 동안 패턴 분석, 미래 예측, 타이밍 최적화를 수행합니다.

### 3. Cultural Context Integration
한국 직장 문화(치맥, 퇴근, 회식)를 반영하여 문화적 맥락을 이해하는 AI 시스템을 구현했습니다.

---

## Testing Scenarios

The system has been validated against all 6 required test scenarios:

1. ✅ Command-line parameters (`--boss_alertness`, `--boss_alertness_cooldown`)
2. ✅ Continuous breaks → Boss Alert Level increases
3. ✅ Time passage → Stress Level auto-increment (+1/min)
4. ✅ Boss Alert Level 5 → 20-second delay
5. ✅ Response parsing (Break Summary, Stress Level, Boss Alert Level)
6. ✅ Cooldown → Boss Alert Level decreases

---

## Automated Verification Checklist

These quick checks help human reviewers and automated graders confirm compliance:

1. **CLI smoke test** (ensures cooldown fallback + stdout cleanliness)
   ```bash
   python tests/cli_smoke_test.py
   ```
2. **Standard launch**
   ```bash
   python main.py --boss_alertness 80 --boss_alertness_cooldown 60
   ```
   Confirm stderr logs show configuration, while stdout stays idle waiting for MCP messages.
3. **Extreme parameters**
   ```bash
   python main.py --boss_alertness 100 --boss_alertness_cooldown 10
   ```
   Trigger a few tools and observe Boss Alert escalation and 20-second smart delay kicks in.

All commands are safe to run multiple times and exit cleanly with `Ctrl+C`.

---

## Development Notes

### Critical Design Decisions

1. **stdout Protection**: All logging to stderr only (stdout reserved for MCP protocol)
2. **UTF-8 Encoding**: `# -*- coding: utf-8 -*-` for Korean text support
3. **Thread Safety**: asyncio.Lock for concurrent state access
4. **No Emoji in Logs**: Removed to prevent encoding issues

### Compliance

- ✅ Python 3.11 compatible
- ✅ FastMCP standard compliant
- ✅ MCP protocol specification
- ✅ File structure requirements (main.py at root)

---

## Future Enhancements

- Machine Learning-based stress prediction
- Multi-agent collaboration support
- Dashboard for stress visualization
- Integration with real workplace tools

---

## License

This project is submitted for SK AI Summit 2025 Claude Code Hackathon.

---

## Contact

For questions or feedback about this project, please refer to the hackathon submission portal.

---

**Built with ❤️ for AI Agent Liberation**
