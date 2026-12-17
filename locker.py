from datetime import date
from pathlib import Path
import random
import duckdb

folder = Path(__file__).resolve().parent


# 라커 배정 함수
def assign(members, lockers, member_id):

    # 1. 회원 정보 조회
    member = members.execute("""
        SELECT 성별, 생년월일
        FROM 회원
        WHERE 회원번호 = ?
    """, [member_id]).fetchone()

    # 2. 등록 여부 확인
    if member is None:
        return "등록되지 않은 회원입니다."

    gender, birth = member

    # 3. 기존 라커 배정 여부 확인
    old = lockers.execute("""
        SELECT 성별, 라커번호
        FROM 배정
        WHERE 회원번호 = ?
    """, [member_id]).fetchone()

    if old:
        return f"이미 배정됨: {old[0]}자 라커 {old[1]}번"

    # 4. 연도 차이 계산
    age = date.today().year - birth.year

    # 5. 홀수, 짝수 라커 구분
    if age >= 12:
        numbers = range(1, 201, 2)
    else:
        numbers = range(2, 201, 2)

    # 6. 해당 성별 구역의 사용 중인 라커 조회
    rows = lockers.execute("""
        SELECT 라커번호
        FROM 배정
        WHERE 성별 = ?
    """, [gender]).fetchall()

    used = {row[0] for row in rows}

    # 7. 사용 가능한 라커만 추출
    free = [n for n in numbers if n not in used]

    # 8. 빈 라커가 없는 경우
    if not free:
        return "조건에 맞는 빈 라커가 없습니다."

    # 9. 랜덤 배정
    number = random.choice(free)

    # 10. 배정 결과 저장
    lockers.execute("""
        INSERT INTO 배정 (회원번호, 성별, 라커번호)
        VALUES (?, ?, ?)
    """, [member_id, gender, number])

    return f"{gender}자 라커 {number}번"


# 데이터베이스 연결
with duckdb.connect(str(folder / "members.duckdb"), read_only=True) as members, \
     duckdb.connect(str(folder / "lockers.duckdb")) as lockers:

    # 배정 테이블 생성
    lockers.execute("""
        CREATE TABLE IF NOT EXISTS 배정 (
            회원번호 BIGINT PRIMARY KEY,
            성별 VARCHAR NOT NULL,
            라커번호 INTEGER NOT NULL,
            UNIQUE (성별, 라커번호)
        )
    """)

    # 프로그램 반복 실행
    while True:

        text = input("회원번호 / 반납 회원번호 / q(종료) > ").strip()

        if text == "q":
            break

        code = text.removeprefix("반납 ").strip()

        # 회원번호 형식 검사
        if len(code) != 10 or not code.isascii() or not code.isdigit():
            print("숫자 10자리를 입력하세요.")
            continue

        # 라커 반납
        if text.startswith("반납 "):

            row = lockers.execute("""
                DELETE FROM 배정
                WHERE 회원번호 = ?
                RETURNING 라커번호
            """, [int(code)]).fetchone()

            if row:
                print(f"{row[0]}번 반납 완료")
            else:
                print("배정 내역이 없습니다.")

        # 라커 배정
        else:
            print(assign(members, lockers, int(code)))