# 일반 유닛 (부모 클래스)
class Unit:
    def __init__(self, name, hp, speed):
        self.name = name
        self.hp = hp
        self.speed = speed
        print(f"{name} 유닛이 생성되었습니다.")

    def move(self, location):
        print(f"{self.name} : {location} 방향으로 이동합니다. [속도 {self.speed}]")

# 공격 유닛 (자식 클래스)
class AttackUnit(Unit):
    def __init__(self, name, hp, speed, damage):
        Unit.__init__(self, name, hp, speed)
        self.damage = damage

    def attack(self, location):
        print(f"{self.name} : {location} 방향으로 적군을 공격합니다. [데미지 {self.damage}]")

# 비행 기능을 가진 클래스
class Flyable:
    def __init__(self, flying_speed):
        self.flying_speed = flying_speed

    def fly(self, name, location):
        print(f"{name} : {location} 방향으로 날아갑니다. [속도 {self.flying_speed}]")

# 공중 공격 유닛 (다중 상속 및 오버라이딩)
class FlyableAttackUnit(AttackUnit, Flyable):
    def __init__(self, name, hp, damage, flying_speed):
        AttackUnit.__init__(self, name, hp, 0, damage) # 지상 스피드 0
        Flyable.__init__(self, flying_speed)

    def move(self, location): # 메소드 오버라이딩
        self.fly(self.name, location)

# 실행 및 예외 처리
try:
    valkyrie = FlyableAttackUnit("발키리", 200, 6, 5)
    valkyrie.move("12시")
    valkyrie.attack("12시")
except Exception as err:
    print(f"예상치 못한 에러 발생: {err}")

# 이 코드는 파이썬 객체 지향 프로그래밍(OOP)의 핵심인 클래스 상속과 다중 상속을 보여줍니다. 
# 부모 클래스의 기능을 이어받으면서도 자식 클래스에서 move 메서드를 재정의(Overriding)하여 지상 유닛과 공중 유닛의 동작을 다르게 구현했습니다. 
# 이 프로젝트를 통해 복잡한 시스템의 구조를 설계하고 코드의 재사용성을 높이는 방법을 익혔습니다.
