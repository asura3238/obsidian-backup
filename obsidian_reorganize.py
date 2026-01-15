import os
import shutil
from pathlib import Path
from datetime import datetime

# ⚠️ 중요: 볼트 경로 설정 (여기를 실제 경로로 변경하세요!)
VAULT_PATH = r"D:\obsidian\Obsidian_PARA"

# 안전 모드: True로 설정하면 실제 이동 없이 미리보기만
DRY_RUN = True  # False로 변경하면 실제 실행

# 백업 생성
def create_backup():
    """백업 폴더 생성"""
    backup_path = Path(VAULT_PATH).parent / f"Obsidian_PARA_백업_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
    shutil.copytree(VAULT_PATH, backup_path)
    print(f"✅ 백업 완료: {backup_path}")
    return backup_path

# 새 폴더 구조 생성
def create_new_structure():
    """새 폴더 구조 생성"""
    base = Path(VAULT_PATH)
    
    folders = [
        # Daily
        "00-Daily/2025-09",
        
        # Projects
        "10-Projects",
        
        # Areas
        "20-Areas/수출관리",
        "20-Areas/품질관리",
        "20-Areas/제품개발",
        
        # Resources
        "30-Resources/규제-법규",
        "30-Resources/임상-연구",
        "30-Resources/회의록",
        "30-Resources/기술문서",
        
        # Archives
        "40-Archives/Daily/2025-05",
        "40-Archives/Daily/2025-06",
        "40-Archives/Daily/2025-07",
        "40-Archives/Daily/2025-08",
        "40-Archives/Work-Logs/스크럼",
        "40-Archives/Work-Logs/일일보고",
        "40-Archives/Projects-Completed",
        
        # Meta
        "_Meta/Personal",
        "_Meta/People",
        "_Meta/Company",
        "_Meta/Templates",
    ]
    
    for folder in folders:
        folder_path = base / folder
        folder_path.mkdir(parents=True, exist_ok=True)
    
    print("✅ 새 폴더 구조 생성 완료")

# 파일 이동 규칙
FILE_MOVES = {
    # === 일기 파일 ===
    # 2025-09 (현재)
    "80-Diary/2025-09": "00-Daily/2025-09",
    
    # 과거 일기
    "80-Diary/2025-06": "40-Archives/Daily/2025-06",
    "80-Diary/2025-07": "40-Archives/Daily/2025-07",
    "80-Diary/2025-08": "40-Archives/Daily/2025-08",
    
    # Diary Archive
    "40-Archive/Diary Archive/Diary 2025-05": "40-Archives/Daily/2025-05",
    "40-Archive/Diary Archive/Diary 2025-06": "40-Archives/Daily/2025-06",
    
    # === 스크럼/일일보고 ===
    "40-Archive/스크럼": "40-Archives/Work-Logs/스크럼",
    "40-Archive/일일보고": "40-Archives/Work-Logs/일일보고",
    
    # === 개인/회사 정보 ===
    "20-Area of Responsibility/국민은행 퇴직연금 금액 운영.md": "_Meta/Personal/국민은행_퇴직연금운영.md",
    "20-Area of Responsibility/회사 건의사항.md": "_Meta/Company/회사_건의사항.md",
    "20-Area of Responsibility/회사 신고.md": "_Meta/Company/회사_신고.md",
    
    # === 인원 정보 ===
    "50-인원,회사/유승종": "_Meta/People",
    "50-인원,회사/제이숲": "_Meta/Company",
    "50-인원,회사/CTK": "_Meta/People",
}

# 파일명 변경 규칙
FILE_RENAMES = {
    # === 10-Projects ===
    "10-Project/✅진행해야 하는 할일들.md": "10-Projects/_진행중인_할일목록.md",
    "10-Project/당근잎 추출물.md": "10-Projects/수출_당근잎추출물규제_20250521.md",
    "10-Project/대만_수출_pif_서류_준비_및_8_월_22_일_전달_계획_2025_08_11.md": "10-Projects/수출_대만PIF서류준비_20250811.md",
    "10-Project/퍼플제이 실크케라틴 워터팩 워터글로우 라인 리뉴얼.md": "10-Projects/제품_실크케라틴리뉴얼_20250627.md",
    "10-Project/새치염색 불량 해결의건.md": "10-Projects/품질_새치염색불량해결_20250516.md",
    
    # === 20-Areas/수출관리 ===
    "20-Area of Responsibility/중동 3개국 화장품 할랄 인증 규제 시장분석 및 대응 전략 연구.md": "20-Areas/수출관리/중동할랄인증_연구.md",
    "20-Area of Responsibility/커버업 새치염색 FDA 등록 INCI 성분 변경 계획 및 검토 구현.md": "20-Areas/수출관리/FDA등록_프로세스.md",
    
    # === 20-Areas/품질관리 ===
    "20-Area of Responsibility/전제품 임상 확인 - 상세페이지 적용.md": "20-Areas/품질관리/임상확인_상세페이지적용.md",
    "20-Area of Responsibility/새치염색등 불량률 판단.md": "20-Areas/품질관리/불량률관리_새치염색.md",
    
    # === 20-Areas/제품개발 ===
    "20-Area of Responsibility/뷰티 화장품 앙또미뇽 베리어 엠 라인 리뉴얼 및 제품 라인 확장 설계.md": "20-Areas/제품개발/베리어엠라인_리뉴얼.md",
    
    # === 30-Resources/규제-법규 ===
    "30-Resource/화장품법 개정 방부 시스템 개선 제품 성분 표기 변경 인체적용시험 결과 활용 운영.md": "30-Resources/규제-법규/화장품법개정_방부시스템.md",
    "30-Resource/PPD 글로벌 규제 현황 비교 분석.md": "30-Resources/규제-법규/PPD글로벌규제_비교분석.md",
    
    # === 30-Resources/임상-연구 ===
    "30-Resource/📝 '실크 케라틴 노워시 앰플 2X' 임상 결과 비교 보고.md": "30-Resources/임상-연구/실크케라틴2X_임상결과보고.md",
    "30-Resource/t‑부틸 알코올 (t‑Butyl Alcohol) 안전성 평가 보고서.md": "30-Resources/임상-연구/t부틸알코올_안전성평가.md",
    
    # === 30-Resources/회의록 ===
    "30-Resource/디킨 월간회의.md": "30-Resources/회의록/디킨월간회의_20250624.md",
    "30-Resource/인수인계 회의_250513.md": "30-Resources/회의록/인수인계회의_20250513.md",
    
    # === 30-Resources/기술문서 ===
    "30-Resource/AI 도구.md": "30-Resources/기술문서/AI도구_목록.md",
    "30-Resource/제이숲 수출 국.md": "30-Resources/기술문서/제이숲수출국_정보.md",
    
    # === 40-Archives/Projects-Completed ===
    "40-Archive/앙또미뇽 회의_250624.md": "40-Archives/Projects-Completed/앙또미뇽회의_20250624.md",
    "40-Archive/이마트 샘플 제작.md": "40-Archives/Projects-Completed/이마트샘플제작_완료.md",
}

def move_files():
    """파일/폴더 이동"""
    base = Path(VAULT_PATH)
    moved_count = 0
    
    for src, dst in FILE_MOVES.items():
        src_path = base / src
        dst_path = base / dst
        
        if src_path.exists():
            try:
                if DRY_RUN:
                    print(f"  [미리보기] 📁 {src} → {dst}")
                else:
                    # 폴더인 경우
                    if src_path.is_dir():
                        dst_path.parent.mkdir(parents=True, exist_ok=True)
                        for item in src_path.rglob('*'):
                            if item.is_file():
                                rel_path = item.relative_to(src_path)
                                target = dst_path / rel_path
                                target.parent.mkdir(parents=True, exist_ok=True)
                                shutil.move(str(item), str(target))
                                moved_count += 1
                        print(f"  ✅ {src} → {dst}")
                    # 파일인 경우
                    else:
                        dst_path.parent.mkdir(parents=True, exist_ok=True)
                        shutil.move(str(src_path), str(dst_path))
                        moved_count += 1
                        print(f"  ✅ {src} → {dst}")
                moved_count += 1
            except Exception as e:
                print(f"  ❌ 이동 실패: {src} - {e}")
        else:
            print(f"  ⚠️  파일 없음: {src}")
    
    if DRY_RUN:
        print(f"\n[미리보기 모드] 이동될 파일: {moved_count}개")
    else:
        print(f"\n✅ 파일 이동 완료: {moved_count}개")

def rename_files():
    """파일명 변경"""
    base = Path(VAULT_PATH)
    renamed_count = 0
    
    for old_name, new_name in FILE_RENAMES.items():
        old_path = base / old_name
        new_path = base / new_name
        
        if old_path.exists():
            try:
                if DRY_RUN:
                    print(f"  [미리보기] ✏️  {old_name} → {new_name}")
                else:
                    new_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(old_path), str(new_path))
                    print(f"  ✅ {old_name} → {new_name}")
                renamed_count += 1
            except Exception as e:
                print(f"  ❌ 변경 실패: {old_name} - {e}")
        else:
            print(f"  ⚠️  파일 없음: {old_name}")
    
    if DRY_RUN:
        print(f"\n[미리보기 모드] 변경될 파일: {renamed_count}개")
    else:
        print(f"\n✅ 파일명 변경 완료: {renamed_count}개")

def cleanup_empty_folders():
    """빈 폴더 정리"""
    base = Path(VAULT_PATH)
    
    # 구 폴더들
    old_folders = [
        "10-Project",
        "20-Area of Responsibility",
        "30-Resource",
        "40-Archive",
        "50-인원,회사",
        "80-Diary",
    ]
    
    for folder in old_folders:
        folder_path = base / folder
        if folder_path.exists() and folder_path.is_dir():
            # 폴더가 비어있으면 삭제
            try:
                if not any(folder_path.iterdir()):
                    folder_path.rmdir()
                    print(f"  🗑️  빈 폴더 삭제: {folder}")
            except:
                print(f"  ⚠️  폴더 삭제 실패 (내용물 확인 필요): {folder}")

def main():
    """메인 실행"""
    
    print("=" * 60)
    print("🚀 옵시디언 볼트 재구조화 스크립트")
    print("=" * 60)
    print(f"\n📂 작업 경로: {VAULT_PATH}")
    print(f"🔒 모드: {'미리보기 (안전)' if DRY_RUN else '실제 실행 (위험)'}\n")
    
    # 경로 존재 확인
    if not Path(VAULT_PATH).exists():
        print(f"❌ 오류: 경로를 찾을 수 없습니다: {VAULT_PATH}")
        print("   스크립트 상단의 VAULT_PATH를 올바른 경로로 수정하세요.")
        return
    
    if DRY_RUN:
        print("💡 미리보기 모드입니다. 실제로 파일이 이동되지 않습니다.")
        print("   문제가 없으면 DRY_RUN = False로 변경하고 다시 실행하세요.\n")
    else:
        # 1. 백업
        print("1️⃣  백업 생성 중...")
        backup_path = create_backup()
    
    # 2. 새 구조 생성
    print("\n2️⃣  새 폴더 구조 생성 중...")
    if not DRY_RUN:
        create_new_structure()
    else:
        print("  [미리보기] 폴더 생성 예정")
    
    # 3. 파일 이동
    print("\n3️⃣  파일 이동 중...")
    move_files()
    
    # 4. 파일명 변경
    print("\n4️⃣  파일명 변경 중...")
    rename_files()
    
    # 5. 빈 폴더 정리
    if not DRY_RUN:
        print("\n5️⃣  빈 폴더 정리 중...")
        cleanup_empty_folders()
    
    print("\n" + "=" * 60)
    if DRY_RUN:
        print("✅ 미리보기 완료!")
        print("=" * 60)
        print("\n💡 다음 단계:")
        print("   1. 위 내용을 확인하세요")
        print("   2. 문제가 없으면 스크립트 상단에서 DRY_RUN = False로 변경")
        print("   3. 다시 실행하세요")
    else:
        print("✅ 재구조화 완료!")
        print("=" * 60)
        print(f"\n💡 문제가 있으면 백업에서 복원하세요:")
        print(f"   {backup_path}")
        print("\n🔍 옵시디언에서 확인해보세요!")

if __name__ == "__main__":
    if DRY_RUN:
        # 미리보기 모드는 바로 실행
        main()
    else:
        # 실제 실행 모드는 확인 필요
        response = input(f"\n⚠️  경고: {VAULT_PATH} 폴더를 재구조화합니다.\n백업을 완료했나요? (yes/no): ")
        
        if response.lower() in ['yes', 'y']:
            main()
        else:
            print("❌ 취소되었습니다. 먼저 백업을 완료하세요!")