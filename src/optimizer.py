# 최적화 모듈 (src/optimizer.py)
# VanillaGD, Momentum 옵티마이저 클래스
# 수렴 경로 시각화 함수


# 최적화: 경사하강법 시각화
# Vanilla GD를 구현하고 f(x,y)=x²+y²에 적용한다
# lr=0.1, 100회 반복 후 (x,y)가 원점 근처(반경 0.1 이내)에 도달함을 확인한다
# 수렴 경로를 등고선 위에 점선으로 출력한다
# lr=0.5 이상에서 최적화 경로가 발산함을 그래프로 확인한다
# Momentum(beta=0.9)을 구현하고 Vanilla GD와 수렴 경로를 비교한다
# 두 옵티마이저의 수렴 경로를 하나의 Figure에 겹쳐 출력한다
# 타원형 함수 f(x,y)=x²+10y²에서도 Vanilla GD와 Momentum의 수렴 경로를 비교하여 Momentum의 이점을 확인한다

















# 여기서부터는 보너스 부분

# Adam 옵티마이저 구현

# 기존 필수 과제인 VanillaGD, Momentum 클래스와 동일한 최적화 모듈에 Adam 클래스를 추가하고, 세 옵티마이저의 수렴 속도 비교 시각화 함수를 함께 구성합니다.

# [] Momentum과 RMSProp을 결합한 Adam 옵티마이저를 구현한다
# [] Vanilla GD, Momentum, Adam의 수렴 속도를 비교한다
# [] 배움 포인트 : 적응적 학습률의 효과를 이해한다



# Newton Method 구현

# 마찬가지로 최적화 기법이므로 NewtonMethod 클래스를 같은 파일에 추가해 경사하강법과 경로·반복 횟수를 비교하고, Hessian 역행렬 계산의 장단점을 주석/Docstring으로 정리합니다.

# [] Hessian(2차 미분)을 활용한 Newton Method를 구현하고 경사하강법과 비교한다
# [] 배움 포인트 : 2차 최적화 기법의 장단점을 이해한다