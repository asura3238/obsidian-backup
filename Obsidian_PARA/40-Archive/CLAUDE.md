# 40-Archive 폴더 운영 지침 (CLAUDE.md)

## 폴더 역할

- **Archive = 완료/종료/미사용 항목 보관소**
- 원칙: **삭제 금지 (Delete Never, Archive Always)**, 검색/참조/재활용 가능
- 목적: 프로젝트 히스토리, 참고용 자료, 재활용 가능 항목 보관

## 현재 보관 내용

- **완료된 프로젝트**: JSOOP 관련 프로젝트, 규제 등록 완료 건
- **일일/주간 보고**: Diary Archive, 스크럼, 주간보고
- **과거 문서**: 공문, 미팅 기록, 분석 자료

## 폴더 구조

```
40-Archive/
├── CLAUDE.md                    # 이 파일
├── JSOOP/                       # JSOOP 관련 완료 프로젝트
│   ├── 81-일일보고/             # 일일 업무 보고
│   ├── 82-스크럼 및 주간보고/    # 스크럼, 주간보고
│   └── [완료된 프로젝트].md
├── Diary Archive/               # 과거 일일 노트
└── [기타 보관 문서].md
```

## 보관 대상

| 원본 폴더 | 이동 조건 | 예시 |
|----------|----------|------|
| `10-Project/` | `status: completed` | 완료된 프로젝트 |
| `20-Area of Responsibility/` | `status: inactive` | 종료된 책임 영역 |
| `30-Resource/` | 3개월 이상 미사용 | 오래된 자료 |

## 프론트매터 규칙

```yaml
---
type: archive
status: archived
archived_date: 2025-01-15       # 이동일자
original_folder: "10-Project"   # 원본 폴더명
# completed_date: 2025-01-14    # Projects만
---
```

## 핵심 원칙

### 1. 삭제 금지 (Delete Never, Archive Always)
- ❌ 삭제: 복구 불가, 정보 손실
- ✅ 보관: 언제든 검색/참조/재활용 가능

### 2. Append Only
- Archive로 이동한 파일은 **수정하지 않음**
- 원본 상태 그대로 보존
- 재활용 시 복사 후 새 파일로 작업

## 작업 지침

### Archive 이동 시
- `original_folder` 필드에 원본 폴더명 기재
- `archived_date` 기록

### 재활용 프로세스
1. Archive에서 파일 **복사** (원본 유지)
2. 새 이름으로 원본 폴더에 생성
3. Frontmatter 수정 (`type`, `status` 등)
4. Archive 원본은 그대로 유지

## 관련 폴더

- **10-Project/**: 완료된 프로젝트 → Archive
- **20-Area of Responsibility/**: 비활성화된 영역 → Archive
- **30-Resource/**: 미사용 자료 → Archive

## Dataview 쿼리 예시

### 최근 보관 항목 (10개)
```dataview
TABLE original_folder, file.mtime as "보관일"
FROM "40-Archive"
WHERE type = "archive"
SORT file.mtime DESC
LIMIT 10
```

### 원본 폴더별 보관 통계
```dataview
TABLE length(rows) as "보관 개수"
FROM "40-Archive"
WHERE type = "archive"
GROUP BY original_folder
```

### 완료된 프로젝트 (Archive)
```dataview
TABLE archived_date, file.link as "프로젝트"
FROM "40-Archive"
WHERE type = "archive"
  AND contains(original_folder, "Project")
SORT archived_date DESC
LIMIT 20
```
