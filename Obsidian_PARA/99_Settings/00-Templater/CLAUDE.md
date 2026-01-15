# 99_Settings/00-Templater 폴더 운영 지침 (CLAUDE.md)

## 폴더 역할

- **Templater = AI 연동 동적 템플릿 보관소**
- Templater 플러그인용 템플릿 (OpenAI/Dify API 연동)
- 원칙: 동적 값 생성, AI 자동화, 일관된 노트 생성

## 템플릿 목록

### 기본 템플릿
| 파일명 | 용도 |
|--------|------|
| `Template-01-BasicSetup.md` | 기본 설정 |
| `Template-02-Title.md` | 제목 자동 생성 (OpenAI GPT-4) |
| `Template-03-Topic.md` | 주제 분류 |
| `Template-04-Index.md` | 인덱스 생성 |
| `Template-05-Tag.md` | 태그 자동 생성 |
| `Template-06-Summary.md` | 요약 생성 |
| `Template-07-Custom-Prompt.md` | 사용자 정의 프롬프트 |
| `Template-17-Daily-Note.md` | 일일 노트 |

### Dify 연동 템플릿
| 파일명 | 용도 |
|--------|------|
| `Template-10-Dify-Chat-Simple.md` | Dify 단순 채팅 |
| `Template-11-Dify-Chat-Custom-Prompt.md` | Dify 커스텀 프롬프트 |
| `Template-12-Dify-Chat-With-Inputs.md` | Dify 입력값 채팅 |
| `Template-13-Dify-Agent.md` | Dify 에이전트 |
| `Template-14-Dify-Agent-News.md` | Dify 뉴스 에이전트 |
| `Template-15-Dify-WorkFlow.md` | Dify 워크플로우 |
| `Template-16-Dify-WorkFlow-Web-Research.md` | Dify 웹 리서치 |

## 업무 템플릿 (별도 폴더)

`99_Settings/templates/` 폴더에 업무용 템플릿 보관:
- QC보고서.md, 기안서.md, RA리서치.md
- 스크럼.md, 주간보고.md, 품질관리리포트.md
- 전성분표.md

## Templater 문법

### 기본 문법
```markdown
<% tp.date.now("YYYY-MM-DD") %>        # 오늘 날짜
<% tp.file.title %>                     # 파일 제목
<% tp.file.cursor(1) %>                 # 커서 위치
<% tp.file.selection() %>               # 선택된 텍스트
```

### OpenAI API 호출 예시
```javascript
<%*
const response = await fetch("https://api.openai.com/v1/chat/completions", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "Authorization": "Bearer YOUR_API_KEY"
  },
  body: JSON.stringify({
    model: "gpt-4",
    messages: [{ role: "user", content: "Generate a title" }]
  })
});
const data = await response.json();
tR += data.choices[0].message.content;
%>
```

## 작업 지침

### 템플릿 사용
1. Obsidian에서 `Ctrl+T` 또는 Templater 명령어 실행
2. 원하는 템플릿 선택
3. 동적 값 자동 입력됨

### 템플릿 수정
- OpenAI API 키는 템플릿 내 하드코딩됨 (주의 필요)
- 새 템플릿 추가 시 `Template-XX-Name.md` 형식 사용
- JavaScript 코드는 `<%* %>` 블록 내 작성

### 주의사항
- API 키 노출 주의 (공개 저장소 금지)
- Dify 템플릿은 Dify 서버 연결 필요
- 템플릿 실행 시 네트워크 연결 필요

## 관련 폴더

- **99_Settings/templates/**: 업무용 정적 템플릿
- **99_Settings/02-Topics/**: 주제 분류 체계
