# 10-Project 폴더 운영 지침 (CLAUDE.md)

## 폴더 역할

- **Projects = 기한이 있는 목표 단위 프로젝트**
- 예시: K-REACH 물질 등록, TSCA 등록, AF 코팅제 시장 공략
- 원칙: 완료 기준 명시, 마감일 설정, 진행 상황 추적

## 현재 진행 중인 프로젝트 유형

- **규제 등록**: K-REACH, TSCA 물질 등록
- **영업 전략**: AF 코팅제 시장 공략, 고객사 영업
- **제품 비교**: 물성 비교표, 대체품 분석
- **미팅 기록**: KC Tech 미팅 등

## 폴더 구조

```
10-Project/
├── CLAUDE.md                    # 이 파일
├── ✅진행해야 하는 할일.md       # 진행 중인 할일 목록
├── [프로젝트명].md              # 개별 프로젝트 노트
└── [주제별 하위폴더]/           # 대형 프로젝트 (예: 미국 수출 대비 TSCA)
```

## 프론트매터 규칙

```yaml
---
type: project
status: todo | in-progress | completed | on-hold
due: 2025-12-31        # ISO 날짜, 마감일
# tags: [priority/high]
---
```

**상태 정의:**
- `todo` - 준비 완료, 미착수
- `in-progress` - 진행 중
- `completed` - 완료
- `on-hold` - 일시 중단

## 작업 지침

### 프로젝트 노트 작성
- 목표(Outcome) 명확히 기술
- 완료 기준(DoD) 체크리스트로 작성
- 진행 로그 날짜별로 기록
- 관련 자료는 `[[30-Resource/자료명]]`으로 링크

### 파일 명명
- `[주제]_[날짜YYMMDD].md` 형식 권장
- 예: `K-REACH 제품등록 현황_FL_20251222.md`

### 프로젝트 완료 시
- `status: completed`로 변경
- 산출물 링크 정리
- 1주 이내 `40-Archive/`로 이동

## 관련 폴더

- **20-Area of Responsibility/**: 프로젝트와 연결된 지속 책임 영역
- **30-Resource/**: 프로젝트에서 참조하는 자료
- **40-Archive/**: 완료된 프로젝트 보관

## Dataview 쿼리 예시

### 진행 중인 프로젝트
```dataview
TABLE status, due, file.mtime as "최종 수정"
FROM "10-Project"
WHERE type = "project" AND status = "in-progress"
SORT due ASC
```

### 마감 임박 (7일 이내)
```dataview
TABLE due, status
FROM "10-Project"
WHERE type = "project"
  AND status != "completed"
  AND due >= date(today)
  AND due <= date(today) + dur(7 days)
SORT due ASC
```
