# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## 프로젝트 개요

이 저장소는 **Obsidian vault** (Obsidian_PARA)입니다. 화학제품/산업소재 회사(FUD)의 제품 관리, 규제 준수, 업무 운영을 위한 개인 지식 관리(PKM) 시스템입니다.

## 저장소 구조

```
Obsidian_PARA/
├── .obsidian/                    # Obsidian 설정 및 플러그인
├── 10-Project/                   # 진행 중인 프로젝트 (K-REACH, TSCA 등록 등)
├── 20-Area of Responsibility/    # 지속적 책임 영역 (제품 관리, QA, 규제)
│   └── 80-Diary/                # 일일 노트, 스크럼, 주간 보고
├── 30-Resource/                  # 참고 자료
│   ├── 30.01협력사_정보/         # 협력사 정보
│   └── 30.02-OJT/               # OJT 자료
├── 40-Archive/                   # 완료된 프로젝트, 보관 자료
├── 60-인원,회사/                 # 인원 및 회사 정보
├── 97_Clippings/                 # 스크랩 기사
├── 98-File/                      # 파일 저장소
└── 99_Settings/                  # 설정 및 템플릿
    ├── 00-Templater/            # Templater 템플릿 (AI 연동)
    ├── templates/               # 업무 템플릿 (QC보고서, 스크럼 등)
    └── 02-Topics/               # 주제 분류
```

## 주요 업무 템플릿

`99_Settings/templates/` 폴더의 업무별 템플릿:
- **QC보고서.md** - 품질 검수 보고서
- **기안서.md** - 기안 문서
- **RA리서치.md** - 해외 규제 리서치
- **스크럼.md** - 데일리 스크럼 노트
- **주간보고.md** - 주간 업무 보고서
- **품질관리리포트.md** - 품질관리 주간 리포트
- **전성분표.md** - 제품 전성분표

## Templater 템플릿

`99_Settings/00-Templater/` 폴더의 AI 연동 템플릿:
- **Template-02-Title.md** - 제목 자동 생성 (OpenAI)
- **Template-03-Topic.md** - 주제 분류
- **Template-05-Tag.md** - 태그 자동 생성
- **Template-06-Summary.md** - 요약 생성
- **Template-10~16** - Dify 연동 템플릿

## 설치된 플러그인

### 커뮤니티 플러그인
- **templater-obsidian** - 동적 템플릿 (OpenAI API 연동)
- **dataview** - 노트 데이터베이스 쿼리
- **smart-composer** - AI 기반 노트 작성
- **smart-connections** - 시맨틱 노트 연결
- **obsidian-excel-to-markdown-table** - Excel → Markdown 변환
- **obsidian-pandoc** - 문서 형식 변환
- **terminal** - 내장 터미널

## 규칙

### 파일 명명
- 한국어 설명 + 날짜 접미사: `[주제]_[날짜YYMMDD].md`
- 예: `K-REACH 제품등록 현황_FL_20251222.md`

### 날짜 형식
- `YYYYMMDD` 또는 `YYYY-MM-DD`

### 링크
- 위키 스타일 링크 `[[제품명]]`로 상호 참조

### 메타데이터
YAML 프론트매터 사용:
```yaml
---
tags: [태그1, 태그2]
created: 2025-10-13
author: 이름
---
```

## MCP 도구 사용

### 옵시디언 작업
- `mcp-obsidian:search_notes` - 노트 검색
- `mcp-obsidian:read_notes` - 노트 읽기
- `filesystem:write_file` - 파일 생성

### 구글 작업
- `google_drive_search` - 회사 문서 검색
- `list_gcal_events` - 일정 확인

### 웹 검색
- `web_search` → `web_fetch` - 규제/인증 정보 검색

## 관련 문서

- **상세 워크플로우 지침**: `99_Settings/CLAUDE.md` (구버전)
- **제품 목록**: `제품정리.md` (80+ 화학제품)
