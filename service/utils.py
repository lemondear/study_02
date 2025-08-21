import os
import random
import numpy as np

def reset_seeds_ver1(seed:int=42) -> None:
    random.seed(seed)
    os.environ['PYTHONHASHSEED'] = str(seed)    # 파이썬 환경변수 시드 고정
    np.random.seed(seed)

# 랜덤을 고정할 때 사용한다.

# 데코레이션 함수 생성
# func -> test_reset_seeds
# 안쪽에서 부터 차례대로 읽어 나오면 된다.
def reset_seeds(func : object, seed : int=42) -> object:
    random.seed(seed)
    os.environ['PYTHONHASHSEED'] = str(seed)    # 파이썬 환경변수 시드 고정
    np.random.seed(seed)

    def wrapper_func(*args, **kwargs):  # 반드시 넣으려는 위치에 정확히 넣어줄 것
        return func(*args, **kwargs)  # func는 모르는 변수기 때문에 외부에서 불러올 것
    
    return wrapper_func  # 데코레이션으로 고정

@reset_seeds  # 주석처리를 풀면서 시드가 고정이된다.
def test_reset_seeds():
    print(np.random.randn())


if __name__ == '__main__':  # 지금 당장 내가 검증이 필요한 함수에 대해 검증하는 방법
    # reset_seeds() : 사전에 어떤 파라미터를 고정할 때
    # -> wrapper_func() : 파라미터를 넘겨 주기 위해서
    # -> test_reset_seeds()
    test_reset_seeds()
# 잘 작동하는 지 확인하는 과정
# 정확하게 어떤 함수를 사용할 수 있을 지 모르기 때문에 특정 함수만을 골라와서 검증하는 방법
# 단순하게 test_reset_seeds() 만 입력해도 실행은 되지만 나중에 패스 오류가 날 수도 있다.