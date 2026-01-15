<%_*
// OpenAI API 키 설정
const OPENAI_API_KEY="[API_KEY_HERE]"_%>

<%_*
// 프롬프트
const index_prompt = `You are an expert in generating an appropriate index properties that will be used in Obsidian Note. Your mission is to generate one or two indexes suitable for given content.
Your generated output must be comma-separated values.

Here is the example output:

### Example Output:

[[🏷️ 강의]], [[🏷️ 패스트캠퍼스-주주총회]]

Here's a list of possible substitutions for index. You must use one of these indexes listed below.

<Index List>
- [[🏷️ 스터디]] : Self studying contents. Mostly development self memo will be this index.
- [[🏷️ 강의]] : Contents used in lectures
- [[🏷️ 외주 프로젝트]] : Enterprise Outsourcing Projects
- [[🏷️ 컨설팅]] : Consulting related contents
- [[🏷️ 사이드 프로젝트]] : Contents related to Side Projects
- [[🏷️ PM]] : Project Management
- [[🏷️ YouTube테디노트]] : Contents related to YouTube 테디노트. 테디노트 YouTube channel treats about AI / RAG / Agent related contents.
- [[🏷️ 패스트캠퍼스-주주총회]] : Fastcampus is a platform for learning AI / RAG / Agent, etc. 주주총회 is a monthly Live seminar session for students.
- [[🏷️ 커리큘럼]] : Curriculum related contents
- [[🏷️ 컨퍼런스]] : Conference related contents
- [[🏷️ 회사운영]] : Company operation related contents
- [[🏷 Daily Notes]] : Daily note related contents
- [[🏷️ 제품 관리]] : 제품 품질, 전성분 관리, 인증 및 갱신 관련 내용  
- [[🏷️ 인증 관리]] : EVE VEGAN, KC 인증, 해외 인증 (CPNP, NMPA 등)
- [[🏷️ 협력사 관리]] : 제조사, 협력사와의 커뮤니케이션 및 품질 관리
- [[🏷️ 수출 관리]] : 해외 수출 서류 준비, 원산지 표시, 수출 규제 대응
- [[🏷️ 문서 관리]] : 기안서, 보고서, 작업 지시서 관리
- [[🏷️ 고객 관리]] : 고객 클레임, 품질 불만 대응, 피드백 관리
- [[🏷️ 비용 관리]] : 제품 개발 비용, 인증 비용, 원가 관리
- [[🏷️ 프로젝트 관리]] : 제품 개발 프로젝트, 협력사 개선 프로젝트
- [[🏷️ 내부 교육]] : 품질 관리, 인증 교육, 업무 효율화 교육
- [[🏷️ 법적 대응]] : KC 인증, 어린이 제품 분류, 법적 리스크 관리
- [[🏷️ 업무 자동화]] : 문서 관리, 보고서 자동화, 생산성 향상 도구
</Index List>

####

[Note] 
- Write your Final Answer in Korean. 
- DO NOT narrate, just write the output without any markdown formatting of wrapping.
- Generated indexes must be related to the content. Otherwise, you will be penalized.
- Generated indexes must be one of the <Index List>
`
_%>
 
<%_*
// frontmatter의 index 속성을 업데이트하는 함수
// @param file: 대상 파일 객체
// @param newIndex: 새로운 인덱스 문자열 (쉼표로 구분된 값)
const processIndex = async (file, newIndex) => {
  await tp.app.fileManager.processFrontMatter(file, (frontmatter) => {
    // 쉼표로 구분된 인덱스를 배열로 변환하고 각 항목의 앞뒤 공백 제거
    const index = newIndex.split(',').map(index => index.trim());
    // frontmatter의 index 속성 업데이트
    frontmatter.index = index.map(index => `${index}`);
  });
};
_%>

<%_*
// OpenAI API를 호출하여 인덱스를 생성하는 함수
async function generateIndex(content) {
    try {
        const response = await tp.obsidian.requestUrl({
            method: "POST",
            url: "https://api.openai.com/v1/chat/completions",
            contentType: "application/json",
            headers: {
                "Authorization": `Bearer ${OPENAI_API_KEY}`,
            },
            body: JSON.stringify({
                model: "gpt-4.1-mini",
                messages: [
                    { "role": "system", "content": index_prompt },
                    { "role": "user", "content": `Here is the content of the note:\n${content}` }
                ]
            })
        });
        
        return response.json.choices[0].message.content;
    } catch (error) {
        console.error('인덱스 생성 중 오류 발생:', error);
        return '인덱스 생성 실패';
    }
}

// 현재 노트의 내용을 가져옵니다
const fileContent = tp.file.content;

// 인덱스를 생성하고 파일에 적용
const index = await generateIndex(fileContent);
const file = tp.config.target_file;
await processIndex(file, index);
_%>