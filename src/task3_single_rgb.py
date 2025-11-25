import cv2
import os
import numpy as np

def main():
    input_path = os.path.expanduser("~/图片/处理/madewohaocai.jpg")
    output_dir = "images"
    
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(input_path):
        print(f"错误: 输入图片不存在 - {input_path}")
        return
    
    img = cv2.imread(input_path)
    if img is None:
        print("错误: 无法读取图片")
        return
    
    # 分离RGB通道
    b, g, r = cv2.split(img)
    
    # 创建各个通道的图片
    zeros = np.zeros_like(b)
    
    # 蓝色通道
    blue_channel = cv2.merge([b, zeros, zeros])
    # 绿色通道  
    green_channel = cv2.merge([zeros, g, zeros])
    # 红色通道
    red_channel = cv2.merge([zeros, zeros, r])
    
    # 保存各个通道
    cv2.imwrite(os.path.join(output_dir, "blue_channel.jpg"), blue_channel)
    cv2.imwrite(os.path.join(output_dir, "green_channel.jpg"), green_channel)
    cv2.imwrite(os.path.join(output_dir, "red_channel.jpg"), red_channel)
    
    print("单RGB通道输出已完成")
    print(f"蓝色通道: {os.path.join(output_dir, 'blue_channel.jpg')}")
    print(f"绿色通道: {os.path.join(output_dir, 'green_channel.jpg')}")
    print(f"红色通道: {os.path.join(output_dir, 'red_channel.jpg')}")
    
    # 显示结果
    cv2.imshow('Blue Channel', blue_channel)
    cv2.imshow('Green Channel', green_channel)
    cv2.imshow('Red Channel', red_channel)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()