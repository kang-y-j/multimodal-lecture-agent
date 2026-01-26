# multimodal-lecture-agent

본 프로젝트는 PPT 파일을 입력으로 받아  
슬라이드 내용을 분석하고, 외부 검색을 통해 부연 설명을 생성하며,  
강의 스크립트·음성·영상까지 자동으로 제작하는  
**LangGraph 기반 멀티모달 AI 강사 Agent**입니다.

## Motivation

기존 LLM 기반 강의 생성 도구는
단일 슬라이드 요약이나 텍스트 생성에 머무르는 경우가 많았습니다.

본 프로젝트에서는
- 슬라이드 간 맥락을 유지하고
- 검색 기반 보강 설명을 결합하며
- 최종적으로 강의 영상까지 생성하는
**End-to-End 강의 생성 Agent**를 구현하는 것을 목표로 했습니다.

## Agent Architecture

PPT Input  
→ Parse Node  
→ Search Node (SerpAPI)  
→ Text Summary Node  
→ Script Generation Node (Context-aware)  
→ TTS Node  
→ Video Generation Node  
→ Accumulate & Merge  
→ Final Lecture Video

![Agent Flow](architecture/agent_flow.mmd)

## Tech Stack

- Python
- LangGraph
- OpenAI API (LLM, TTS)
- SerpAPI
- FFmpeg
- Stable-Whisper
- Gradio

## Example Output

- 입력: 다중 슬라이드 PPT
- 출력:
  - 슬라이드별 강의 영상 (MP4)
  - 전체 강의 영상 (MP4)
  - 강의 스크립트 (TXT)
  - 자막 파일 (SRT)

## Limitations & Future Work

- LLM 기반 요약·스크립트의 일관성 이슈
- Whisper 자막 생성의 비용 및 속도 문제
- 검색 결과 품질에 대한 의존성

향후에는
- 평가 기준 구조화
- 멀티 에이전트 분리
- 클라우드 배포(AWS) 확장을 고려하고 있습니다.

