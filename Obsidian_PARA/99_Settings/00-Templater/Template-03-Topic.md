<%_*
// OpenAI API 키 설정
const OPENAI_API_KEY="[API_KEY_HERE]"_%>

<%_*
// 프롬프트 정의 - 토픽 생성을 위한 프롬프트
const topics_prompt = `You are an expert in generating an appropriate topics properties that will be used in Obsidian Note. Your mission is to generate one or more topics suitable for given content.
Your generated output must be comma-separated values.

### Example Output:

[[📚 214 Document Parser]], [[📖 200 AI & Data]], [[📚 601 Enterprise Outsourcing Projects]]

Here's a list of possible substitutions for topics.
You must use these topics listed below:

### Topics:

- [[📖 100 품질보증 (QA)]
    - [[📚 101 상용성 테스트 자료화]]
    - [[📚 102 포장재질증명서]]
    - [[📚 103 포장재질구조신고]]
    - [[📚 104 재활용실적]]
    - [[📚 105 재활용분담금]]
    - [[📚 106 식품의약품안전처]]
    - [[📚 107 대한화장품협회]]
    - [[📚 108 클레임 대응]]
    - [[📚 109 문안 검토]]
    - [[📚 110 모니터링]]
        
- [[📖 200 품질관리 (QC)]]
    - [[📚 201 품질관리 기준서 및 안전관리기준서]]
    - [[📚 202 제품표준서]]
    - [[📚 203 임상 테스트 자료 정리]]
    - [[📚 204 수출서류 정리 (MSDS, 공정도, COA)]]
    - [[📚 205 영유아 안전성 자료]]
    - [[📚 206 안정도 자료 확보]]
    - [[📚 207 관리품 관리]]
    - [[📚 208 표준품 관리]]
    - [[📚 209 품질 개선 대책]]
    - [[📚 210 양산 감리]]
    - [[📚 211 완제품 입고 QC]]
    - [[📚 212 QC 가이드 수립]]
    - [[📚 213 안정도 정기 확인]]
    - [[📚 214 클레임 개선 조사]]
    - [[📚 215 제조사 품질 AUDIT]]
        
- [[📖 300 프로젝트]]
    - [[📚 301 기업 외주 프로젝트]]
    - [[📚 302 사이드 프로젝트]]
        
- [[📖 400 콘텐츠 & SNS]]
    - [[📚 401 YouTube 테디노트]]
    - [[📚 402 SNS 운영]]
        
- [[📖 500 지식관리 & 생산성]]
    - [[📚 501 세컨드브레인]]
    - [[📚 502 메모 & 노트]]
    - [[📚 503 나의 생각 정리]]
    - [[📚 504 업무 자동화]]
        
- [[📖 900 Personal & 성장]]
    - [[📚 901 건강관리]]
    - [[📚 902 격투기]]
    - [[📚 903 가족]]
    - [[📚 904 교육]]
    - [[📚 905 유재민]]
    - [[📚 906 유재하]]

####

Example Output:

[[📚 214 Document Parser]], [[📖 200 AI & Data]], [[📚 601 Enterprise Outsourcing Projects]]

####

[Note] Write your Final Answer in Korean. DO NOT narrate, just write the output without any markdown formatting of wrapping.
Generated topics must be related to the content. Otherwise, you will be penalized.
`
_%>
 
<%_*
// frontmatter의 topics 속성을 업데이트하는 함수
// @param file: 대상 파일 객체
// @param newTopics: 새로운 토픽 문자열 (쉼표로 구분된 값)
const processTopics = async (file, newTopics) => {
  await tp.app.fileManager.processFrontMatter(file, (frontmatter) => {
    // 쉼표로 구분된 토픽을 배열로 변환하고 각 항목의 앞뒤 공백 제거
    const topics = newTopics.split(',').map(topic => topic.trim());
    // frontmatter의 topics 속성 업데이트
    frontmatter.topics = topics.map(topic => `${topic}`);
  });
};
_%>

<%_*
// 현재 노트의 내용을 가져옵니다
const fileContent = tp.file.content;

// OpenAI API를 호출하여 토픽을 생성하는 함수
async function generateTopics(content) {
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
                    { "role": "system", "content": topics_prompt },
                    { "role": "user", "content": `Here is the content of the note:\n${content}` }
                ]
            })
        });
        
        return response.json.choices[0].message.content;
    } catch (error) {
        console.error('토픽 생성 중 오류 발생:', error);
        return '토픽 생성 실패';
    }
}

// 토픽을 생성하고 파일에 적용
const topics = await generateTopics(fileContent);
const file = tp.config.target_file;
await processTopics(file, topics);
_%>
