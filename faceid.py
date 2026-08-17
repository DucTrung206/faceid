import time

sprite = Sprite('Stage')
ml = MachineLearningEnvironment()
ml.video("on", 0)

while True:
    ml.analysecamera()
    if ml.isidentifiedclass("trung"):
        khuon_mat_chinh_sac = 1
        khuon_mat_khong_hop_le = 0
        print("xin chao trung")
    else:
        khuon_mat_chinh_sac = 0
        khuon_mat_khong_hop_le = 1
        print("Khong phai trung vui long di ra")
        
    time.sleep(0.5)
