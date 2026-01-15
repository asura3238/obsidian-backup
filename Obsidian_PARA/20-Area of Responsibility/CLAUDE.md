# 20-Area of Responsibility 폴더 운영 지침 (CLAUDE.md)

## 폴더 역할

- **Areas = 기한 없는 지속적 책임 영역**
- 예시: 제품 관리, 품질관리(QA), 규제 준수, K-REACH 등록 현황
- 원칙: 정기 리뷰, 상태 관리, 프로젝트와 명확 구분

## 현재 관리 중인 영역

- **제품 소개**: 쿨런트(Coolant), 불소 용제(Fluorine Solvent)
- **규제 현황**: K-REACH 제품등록 현황 (FL, FUD)
- **일일 업무**: 80-Diary/ 하위 폴더 (스크럼, 주간보고)

## 폴더 구조

```
20-Area of Responsibility/
├── CLAUDE.md                           # 이 파일
├── 80-Diary/                           # 일일 노트, 스크럼, 주간보고
├── K-REACH 제품등록 현황_*.md          # 규제 등록 현황
├── 🌡️ 쿨런트(Coolant) 에대한 소개.md   # 제품 소개
└── 🧪 불소 용제 에 대한 소개.md         # 제품 소개
```

## 프론트매터 규칙

```yaml
---
type: area
status: active | inactive | archived
# review_cycle: monthly
# tags: [area/qa, area/regulation]
---
```

**상태 정의:**
- `active` - 현재 운영 중
- `inactive` - 일시 중단
- `archived` - 더 이상 관리 안 함 → `40-Archive/`로 이동

## 작업 지침

### Area 노트 작성
- 영역의 목적과 책임 범위 명시
- 월 1회 리뷰 로그 업데이트
- 관련 프로젝트는 `[[10-Project/프로젝트명]]`으로 링크

### 80-Diary 관리
- 일일 스크럼 노트
- 주간 업무 보고서
- 월별 폴더로 정리

### Area vs Project 구분
| 항목 | Projects (10-Project) | Areas (20-Area) |
|------|----------------------|-----------------|
| 완료 기준 | 있음 (DoD) | 없음 (지속) |
| 마감일 | 있음 (`due`) | 없음 |
| 끝나면? | Archive 이동 | 계속 유지 |
| 예시 | "TSCA 등록" | "규제 준수 관리" |

## 관련 폴더

- **10-Project/**: Area에서 파생된 구체적 프로젝트
- **30-Resource/**: 참고 자료
- **40-Archive/**: 비활성화된 Area 보관

## Dataview 쿼리 예시

### 활성 영역 목록
```dataview
TABLE status, file.mtime as "최종 리뷰"
FROM "20-Area of Responsibility"
WHERE type = "area" AND status = "active"
SORT file.mtime DESC
```

### 리뷰 필요 영역 (30일 이상 미리뷰)
```dataview
TABLE file.mtime as "마지막 리뷰"
FROM "20-Area of Responsibility"
WHERE type = "area"
  AND status = "active"
  AND file.mtime < date(today) - dur(30 days)
SORT file.mtime ASC
```
