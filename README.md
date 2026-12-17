<details>
<summary>ENG (English Version)</summary>

# Locker Assignment Kiosk

## About This Project

While studying databases, I came across DuckDB and started thinking about how I could apply it to a practical project.

One day, while using the locker assignment kiosk at the sports center I regularly visit, I became curious about how locker numbers were assigned to members.

How does the system decide which locker to assign? Does it simply generate a random number, or does it consider factors such as gender, age, and locker availability?

This curiosity inspired me to develop my own locker assignment algorithm using Python and DuckDB.

For this project, I defined my own assignment rules and implemented a program that retrieves member information from a database, identifies available lockers, and randomly assigns a locker based on predefined conditions.

The current version runs in a console environment. I plan to develop a graphical kiosk interface using Tkinter or CustomTkinter in the future.

## Development Environment

| Category | Technology |
| --- | --- |
| Programming Language | Python 3.13.5 |
| Database | DuckDB 2.0.1 |
| Query Language | SQL |
| Data Preparation | Microsoft Excel, CSV |
| IDE | Visual Studio Code |

## Python Libraries

| Library | Purpose |
| --- | --- |
| duckdb | Database connection and SQL execution |
| random | Random locker selection |
| datetime | Calculation of the difference between the current year and birth year |
| pathlib | Database file path management |

## Dataset

A synthetic dataset containing 500 members was created for this project.

| Attribute | Description |
| --- | --- |
| Member ID | 10-digit identification number |
| Name | Three randomly generated uppercase letters |
| Gender | Male or Female |
| Date of Birth | Between 1945 and 2021 |
| Registration Date | Between January 1, 2014 and December 17, 2026 |
| Phone Number | Randomly generated phone number |

### Member ID Generation

Each member ID consists of a six-digit registration date and a four-digit sequence number.

```text
YYMMDD + XXXX
```

The sequence number starts from 0001 for each registration date.

| Registration Date | Sequence Number | Member ID |
| --- | --- | --- |
| 2026-12-16 | 0001 | 2612160001 |
| 2026-12-16 | 0002 | 2612160002 |
| 2026-12-17 | 0001 | 2612170001 |
| 2026-12-17 | 0002 | 2612170002 |

Member IDs were generated using the TEXT and COUNTIF functions in Microsoft Excel.

```excel
=TEXT(D2,"yymmdd")&TEXT(COUNTIF($D$2:D2,D2),"0000")
```

After checking for duplicate member IDs, the dataset was imported into DuckDB.

## Database Structure

Two separate database files are used to manage member information and locker assignments.

### members.duckdb

Stores member information and is accessed in read-only mode.

| Column | Data Type | Description |
| --- | --- | --- |
| 회원번호 | BIGINT | Member ID |
| 이름 | VARCHAR | Name |
| 성별 | VARCHAR | Gender |
| 생년월일 | DATE | Date of Birth |
| 가입일 | DATE | Registration Date |
| 전화번호 | VARCHAR | Phone Number |

### lockers.duckdb

Stores current locker assignments.

```sql
CREATE TABLE IF NOT EXISTS 배정 (
    회원번호 BIGINT PRIMARY KEY,
    성별 VARCHAR NOT NULL,
    라커번호 INTEGER NOT NULL,
    UNIQUE (성별, 라커번호)
);
```

The primary key prevents a member from being assigned multiple lockers simultaneously.

The composite unique constraint prevents duplicate locker assignments within the same locker room while allowing identical locker numbers in separate locker rooms.

## Locker Assignment Algorithm

### Locker Configuration

- 200 lockers for male members
- 200 lockers for female members
- 400 lockers in total

### Assignment Rules

The following rules were defined for this project.

The year difference is calculated by subtracting the member's birth year from the current year.

| Gender | Year Difference | Available Locker Numbers |
| --- | --- | --- |
| Male | Less than 12 | 2, 4, 6, ..., 200 |
| Male | 12 or more | 1, 3, 5, ..., 199 |
| Female | Less than 12 | 2, 4, 6, ..., 200 |
| Female | 12 or more | 1, 3, 5, ..., 199 |

### Assignment Process

1. Receive a member ID.
2. Retrieve member information from DuckDB.
3. Check whether the member is registered.
4. Check whether the member already has a locker.
5. Determine the appropriate locker range based on gender and birth year.
6. Retrieve occupied locker numbers.
7. Exclude occupied lockers from the available candidates.
8. Randomly select an available locker.
9. Store the assignment in DuckDB.
10. Display the assigned locker number.

### Core Algorithm

```python
age = date.today().year - birth.year

if age >= 12:
    numbers = range(1, 201, 2)
else:
    numbers = range(2, 201, 2)

rows = lockers.execute("""
    SELECT 라커번호
    FROM 배정
    WHERE 성별 = ?
""", [gender]).fetchall()

used = {row[0] for row in rows}

free = [n for n in numbers if n not in used]

if not free:
    return "조건에 맞는 빈 라커가 없습니다."

number = random.choice(free)
```

A Python set is used to store occupied locker numbers. List comprehension is then used to identify available lockers before selecting a random number.

## Features

- Member identification using a 10-digit member ID
- Member information retrieval from DuckDB
- Locker assignment based on gender and birth year
- Random selection of available lockers
- Prevention of duplicate locker assignments
- Retrieval of existing locker assignments
- Locker return and reassignment
- Persistent storage of locker assignments
- Handling of invalid and unregistered member IDs
- Handling of insufficient locker availability

## How to Run

### Install Dependencies

```bash
python -m pip install duckdb==2.0.1
```

### Run the Program

```bash
python locker.py
```

The `members.duckdb` file must be located in the same directory as `locker.py`.

The `lockers.duckdb` file is automatically created when the program is executed for the first time.

### Usage

| Input | Description |
| --- | --- |
| `2205040001` | Assign a locker |
| `반납 2205040001` | Return the assigned locker |
| `q` | Exit the program |

## What I Learned

Through this project, I gained practical experience in importing CSV data into DuckDB and connecting a database to a Python application.

During development, I had to consider several situations, including repeated requests from the same member, occupied lockers, locker returns, and cases where no eligible lockers were available.

I also learned how primary keys and unique constraints can be used to maintain data integrity and prevent duplicate assignments.

This project gave me an opportunity to explore how database concepts and Python programming can be applied to a system that I encounter in everyday life.

## Future Plans

I plan to develop a graphical user interface using Tkinter or CustomTkinter.

The next stage of this project will focus on implementing a kiosk interface that allows members to scan their membership barcodes, receive locker assignments, and return their lockers.

- Kiosk interface development using Tkinter or CustomTkinter
- Membership barcode scanner integration
- Locker assignment and return screens
- Real-time locker availability display

My ultimate goal is to develop a functional locker assignment kiosk similar to the one I use at my local sports center.

</details>

<details open>
<summary>KOR (한국어 버전)</summary>

# 체육센터 라커 자동 배정 키오스크

## 프로젝트 소개

데이터베이스에 대해 공부하던 중 DuckDB를 알게 되었고, 이를 어디에 활용해 볼 수 있을지 고민하게 되었습니다.

그러던 중 평소 제가 다니고 있는 체육센터에서 라커 번호를 배정해 주는 키오스크를 보면서 문득 궁금한 점이 생겼습니다.

회원 바코드를 인식시키면 라커 번호가 자동으로 배정되는데, 과연 어떤 알고리즘을 통해 라커 번호가 배정되는 것일까?

단순히 랜덤으로 번호를 배정하는 것인지, 회원의 성별이나 나이, 현재 라커의 사용 여부 등 여러 가지 조건을 고려하여 배정하는 것인지 궁금해졌습니다.

이러한 궁금증을 계기로 직접 라커 번호를 배정하는 알고리즘을 만들어 보고자 하였습니다.

라커 배정에 필요한 조건을 직접 설정하고 Python을 활용하여 DuckDB에 저장된 회원 정보를 조회한 뒤, 해당 회원의 조건에 맞는 라커 번호를 랜덤으로 배정하는 프로그램을 구현해 보았습니다.

현재는 콘솔 환경에서 실행할 수 있도록 구현하였으며, 추후 Tkinter 또는 CustomTkinter를 활용하여 실제 키오스크와 유사한 화면을 구현할 예정입니다.

## 개발 환경

| 구분 | 사용 기술 |
| --- | --- |
| Programming Language | Python 3.13.5 |
| Database | DuckDB 2.0.1 |
| Query Language | SQL |
| Data Preparation | Microsoft Excel, CSV |
| IDE | Visual Studio Code |

## 사용 라이브러리

| Library | 사용 목적 |
| --- | --- |
| duckdb | 데이터베이스 연결 및 SQL 실행 |
| random | 랜덤 라커 번호 추출 |
| datetime | 현재 연도와 출생 연도 차이 계산 |
| pathlib | 데이터베이스 파일 경로 관리 |

## 데이터 구성

프로젝트에 활용하기 위해 가상의 체육센터 회원 500명의 데이터를 생성하였습니다.

| 속성 | 설명 |
| --- | --- |
| 회원번호 | 10자리의 고유 번호 |
| 이름 | 영문 대문자 3자리 |
| 성별 | 남 / 여 |
| 생년월일 | 1945년생 ~ 2021년생 |
| 가입일 | 2014년 1월 1일 ~ 2026년 12월 17일 |
| 전화번호 | 임의로 생성한 전화번호 |

### 회원번호 생성 규칙

회원번호는 가입일 6자리와 일련번호 4자리를 조합하여 총 10자리로 구성하였습니다.

```text
YYMMDD + XXXX
```

동일한 가입일을 가진 회원에게 순차적으로 일련번호를 부여하고, 가입일이 달라지면 다시 0001부터 시작하도록 설정하였습니다.

| 가입일 | 일련번호 | 회원번호 |
| --- | --- | --- |
| 2026-12-16 | 0001 | 2612160001 |
| 2026-12-16 | 0002 | 2612160002 |
| 2026-12-17 | 0001 | 2612170001 |
| 2026-12-17 | 0002 | 2612170002 |

회원번호는 Microsoft Excel의 TEXT 함수와 COUNTIF 함수를 활용하여 생성하였습니다.

```excel
=TEXT(D2,"yymmdd")&TEXT(COUNTIF($D$2:D2,D2),"0000")
```

생성된 회원번호의 중복 여부를 확인한 후 CSV 파일을 DuckDB로 가져와 회원 테이블을 구성하였습니다.

## 데이터베이스 구성

회원 정보와 라커 배정 현황을 각각의 데이터베이스 파일로 구분하여 관리하였습니다.

### members.duckdb

회원 정보를 저장하는 데이터베이스로 읽기 전용으로 연결하였습니다.

| Column | Data Type | Description |
| --- | --- | --- |
| 회원번호 | BIGINT | 회원 고유 번호 |
| 이름 | VARCHAR | 회원 이름 |
| 성별 | VARCHAR | 회원 성별 |
| 생년월일 | DATE | 회원 생년월일 |
| 가입일 | DATE | 체육센터 가입일 |
| 전화번호 | VARCHAR | 회원 전화번호 |

### lockers.duckdb

현재 라커를 사용하고 있는 회원과 라커 배정 현황을 저장하는 데이터베이스입니다.

```sql
CREATE TABLE IF NOT EXISTS 배정 (
    회원번호 BIGINT PRIMARY KEY,
    성별 VARCHAR NOT NULL,
    라커번호 INTEGER NOT NULL,
    UNIQUE (성별, 라커번호)
);
```

회원번호를 기본 키로 설정하여 한 명의 회원이 여러 개의 라커를 동시에 배정받는 것을 방지하였습니다.

또한 남자 탈의실과 여자 탈의실에 동일한 번호의 라커가 존재할 수 있으므로 성별과 라커번호를 조합하여 UNIQUE 제약조건을 설정하였습니다.

이를 통해 남자 라커 10번과 여자 라커 10번은 동시에 사용할 수 있지만, 같은 탈의실의 10번 라커가 두 명의 회원에게 동시에 배정되는 것을 방지하였습니다.

## 라커 배정 알고리즘

### 라커 구성

- 남자 라커 200개
- 여자 라커 200개
- 총 400개의 라커

### 라커 배정 조건

프로젝트를 위해 다음과 같은 라커 배정 조건을 직접 설정하였습니다.

현재 연도에서 회원의 출생 연도를 뺀 값을 기준으로 홀수와 짝수 라커를 구분하였습니다.

| 성별 | 연도 차이 | 배정 가능한 라커 번호 |
| --- | --- | --- |
| 남성 | 12년 미만 | 2, 4, 6, ..., 200 |
| 남성 | 12년 이상 | 1, 3, 5, ..., 199 |
| 여성 | 12년 미만 | 2, 4, 6, ..., 200 |
| 여성 | 12년 이상 | 1, 3, 5, ..., 199 |

### 라커 배정 과정

1. 회원번호 입력
2. DuckDB에 저장된 회원 정보 조회
3. 등록된 회원인지 확인
4. 기존에 배정받은 라커가 있는지 확인
5. 성별과 출생 연도에 따라 배정 가능한 라커 번호 구분
6. 현재 사용 중인 라커 번호 조회
7. 사용 중인 라커를 제외한 라커 목록 생성
8. 사용 가능한 라커 중 랜덤으로 번호 추출
9. DuckDB에 라커 배정 내역 저장
10. 배정된 라커 번호 출력

### 주요 알고리즘

```python
age = date.today().year - birth.year

if age >= 12:
    numbers = range(1, 201, 2)
else:
    numbers = range(2, 201, 2)

rows = lockers.execute("""
    SELECT 라커번호
    FROM 배정
    WHERE 성별 = ?
""", [gender]).fetchall()

used = {row[0] for row in rows}

free = [n for n in numbers if n not in used]

if not free:
    return "조건에 맞는 빈 라커가 없습니다."

number = random.choice(free)
```

Python의 Set 자료형을 활용하여 사용 중인 라커 번호를 저장하고, List Comprehension을 활용하여 사용 가능한 라커 번호를 추출하였습니다.

이후 random 라이브러리의 choice() 함수를 활용하여 라커 번호를 랜덤으로 배정하였습니다.

## 주요 기능

- 10자리 회원번호를 활용한 회원 식별
- DuckDB에 저장된 회원 정보 조회
- 성별 및 출생 연도에 따른 라커 구분
- 사용 가능한 라커 번호 랜덤 배정
- 동일 회원의 중복 배정 방지
- 동일 라커 번호의 중복 배정 방지
- 기존에 배정받은 라커 번호 재안내
- 라커 반납 및 재배정
- 프로그램 종료 후에도 라커 배정 내역 유지
- 미등록 회원 및 잘못된 회원번호 입력 처리
- 배정 가능한 라커가 없는 경우 예외 처리

## 실행 방법

### 라이브러리 설치

```bash
python -m pip install duckdb==2.0.1
```

### 프로그램 실행

```bash
python locker.py
```

`members.duckdb` 파일은 `locker.py`와 동일한 경로에 위치해야 합니다.

`lockers.duckdb` 파일은 프로그램 최초 실행 시 자동으로 생성됩니다.

### 사용 방법

| 입력값 | 실행 내용 |
| --- | --- |
| `2205040001` | 라커 번호 배정 |
| `반납 2205040001` | 배정받은 라커 반납 |
| `q` | 프로그램 종료 |

## 프로젝트를 통해 배운 점

이번 프로젝트를 통해 CSV 파일을 DuckDB로 가져와 데이터베이스를 구축하고 Python과 연동하여 데이터를 조회하고 관리하는 과정을 경험할 수 있었습니다.

처음에는 단순히 Python의 random 라이브러리를 활용하여 라커 번호를 배정하면 될 것이라고 생각하였습니다.

하지만 직접 알고리즘을 구현하는 과정에서 이미 사용 중인 라커가 있는 경우, 동일한 회원이 여러 번 라커 배정을 요청하는 경우, 라커를 반납한 후 다른 회원이 해당 라커를 사용해야 하는 경우 등 생각보다 고려해야 할 조건들이 많다는 것을 알게 되었습니다.

또한 데이터베이스의 기본 키(Primary Key)와 고유 제약조건(Unique Constraint)을 활용하여 중복 배정을 방지하는 과정을 통해 데이터 무결성의 중요성을 이해할 수 있었습니다.

무엇보다 평소 일상생활에서 접하고 있던 서비스가 어떤 알고리즘을 통해 작동할 수 있을지 고민하고, 그동안 공부했던 Python과 SQL을 활용하여 직접 구현해 볼 수 있었다는 점에서 의미가 있었던 프로젝트였습니다.

## 향후 개발 계획

현재는 콘솔 환경에서 회원번호를 직접 입력하여 라커 번호를 배정하고 반납하는 기능까지 구현하였습니다.

추후에는 Python의 Tkinter 또는 CustomTkinter를 활용하여 실제 체육센터에서 사용하는 키오스크와 유사한 GUI 환경을 구현해 볼 예정입니다.

- Tkinter 또는 CustomTkinter를 활용한 키오스크 화면 구현
- 회원 바코드 스캐너 연동
- 라커 배정 및 반납 화면 구현
- 실시간 라커 사용 현황 표시

최종적으로는 현재 제가 다니고 있는 체육센터의 키오스크처럼 회원 바코드를 인식시키면 회원 정보를 조회하고 조건에 맞는 라커 번호를 자동으로 배정해 주는 프로그램을 완성하는 것을 목표로 하고 있습니다.

</details>
