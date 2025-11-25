import cv2
import os
import numpy as np

def main():
    input_path = os.path.expanduser("~/图片/处理/madewohaocai.jpg")
    output_dir = "images"
    output_path = os.path.join(output_dir, "rotated_45.jpg")
    
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(input_path):
        print(f"错误: 输入图片不存在 - {input_path}")
        return
    
    img = cv2.imread(input_path)
    if img is None:
        print("错误: 无法读取图片")
        return
    
    # 获取图片尺寸
    height, width = img.shape[:2]
    
    # 计算旋转中心
    center = (width // 2, height // 2)
    
    # 创建旋转矩阵（向左旋转45度）
    rotation_matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
    
    # 计算旋转后的图片尺寸
    cos_val = np.abs(rotation_matrix[0, 0])
    sin_val = np.abs(rotation_matrix[0, 1])
    new_width = int((height * sin_val) + (width * cos_val))
    new_height = int((height * cos_val) + (width * sin_val))
    
    # 调整旋转矩阵以考虑尺寸变化
    rotation_matrix[0, 2] += (new_width / 2) - center[0]
    rotation_matrix[1, 2] += (new_height / 2) - center[1]
    
    # 应用旋转
    rotated_img = cv2.warpAffine(img, rotation_matrix, (new_width, new_height))
    
    # 保存结果
    cv2.imwrite(output_path, rotated_img)
    print(f"旋转45度图片已保存: {output_path}")
    
    # 显示结果
    cv2.imshow('Rotated 45 Degrees', rotated_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()