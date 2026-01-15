# 30-Resource 폴더 운영 지침 (CLAUDE.md)

## 폴더 역할

- **Resources = 주제별 참고 자료 및 관심사**
- 예시: 협력사 정보, OJT 자료, 제품 비교 분석, 미팅 회의록
- 원칙: 재사용 중심, 출처 명시, 3개월 미사용 시 Archive 검토

## 현재 보관 중인 자료 유형

- **협력사 정보**: 30.01협력사_정보/
- **OJT 자료**: 30.02-OJT/
- **제품 비교**: Fyrquel 300 vs AD-4000, JuHua 대체 제품 비교
- **미팅 회의록**: 화상 미팅 기록

## 폴더 구조

```
30-Resource/
├── CLAUDE.md                        # 이 파일
├── 30.01협력사_정보/                 # 협력사 정보
├── 30.02-OJT/                       # OJT 교육 자료
├── [제품 비교].md                   # 제품 비교 분석
└── [미팅 회의록].md                 # 미팅 기록
```

## 프론트매터 규칙

```yaml
---
type: resource
status: active | archived
category: "협력사" | "OJT" | "제품분석" | "회의록"
# source: "출처"
# author: "작성자"
# url: "https://..."
---
```

**상태 정의:**
- `active` - 현재 참고 중
- `archived` - 3개월 이상 미사용 → `40-Archive/`로 이동

## 작업 지침

### Resource 노트 작성
- 출처 명시 (source, author, url)
- 핵심 내용 요약 (3줄 요약 권장)
- 관련 프로젝트/영역 링크

### 카테고리 분류
- **협력사 정보**: 거래처, 파트너사 정보
- **OJT**: 교육 자료, 가이드
- **제품분석**: 제품 비교, 물성 분석
- **회의록**: 미팅, 화상회의 기록

### 3개월 룰
- `file.mtime < 90일` 자료는 Archive 검토
- 자주 참조하는 자료는 active 유지

## 관련 폴더

- **10-Project/**: Resources를 참조하는 프로젝트
- **20-Area of Responsibility/**: Resources를 참조하는 책임 영역
- **40-Archive/**: 미사용 자료 보관

## Dataview 쿼리 예시

### 카테고리별 자료
```dataview
TABLE file.mtime as "최종 수정", category
FROM "30-Resource"
WHERE type = "resource" AND status = "active"
SORT category ASC, file.mtime DESC
```

### 미사용 자료 (3개월 이상, Archive 후보)
```dataview
TABLE category, file.mtime as "최종 접근"
FROM "30-Resource"
WHERE type = "resource"
  AND status = "active"
  AND file.mtime < date(today) - dur(90 days)
SORT file.mtime ASC
```

### 최근 추가 자료 (30일 이내)
```dataview
TABLE category, file.ctime as "추가일"
FROM "30-Resource"
WHERE file.ctime >= date(today) - dur(30 days)
SORT file.ctime DESC
```
