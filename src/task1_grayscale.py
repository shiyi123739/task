import cv2
import os
import numpy as np

def main():
    # 图片路径 - 请根据您的实际路径修改
    input_path = os.path.expanduser("~/图片/处理/madewohaocai.jpg")
    output_dir = "images"
    output_path = os.path.join(output_dir, "grayscale.jpg")
    
    # 创建输出目录
    os.makedirs(output_dir, exist_ok=True)
    
    # 读取图片
    if not os.path.exists(input_path):
        print(f"错误: 输入图片不存在 - {input_path}")
        return
    
    img = cv2.imread(input_path)
    if img is None:
        print("错误: 无法读取图片")
        return
    
    # 转换为灰度图
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    # 保存结果
    cv2.imwrite(output_path, gray_img)
    print(f"灰度图已保存: {output_path}")
    
    # 显示结果
    cv2.imshow('Grayscale Image', gray_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()