import cv2
import os
import numpy as np

def main():
    input_path = os.path.expanduser("~/图片/处理/madewohaocai.jpg")
    output_dir = "images"
    output_path = os.path.join(output_dir, "white_to_black.jpg")
    
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(input_path):
        print(f"错误: 输入图片不存在 - {input_path}")
        return
    
    img = cv2.imread(input_path)
    if img is None:
        print("错误: 无法读取图片")
        return
    
    # 将白色背景(接近白色的像素)变为黑色
    # 定义白色的阈值
    white_threshold = 200
    mask = np.all(img > white_threshold, axis=2)
    
    # 创建副本并修改
    result = img.copy()
    result[mask] = [0, 0, 0]  # 设置为黑色
    
    # 保存结果
    cv2.imwrite(output_path, result)
    print(f"白色背景变黑已保存: {output_path}")
    
    # 显示结果
    cv2.imshow('White to Black', result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()