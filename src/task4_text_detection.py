import cv2
import os
import numpy as np

def main():
    # 修正文件名 - 使用正确的 "madewohaocai.jpg"
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(script_dir)
    input_path = os.path.join(project_root, "madewohaocai.jpg") 
    
    output_dir = os.path.join(project_root, "images")
    output_path = os.path.join(output_dir, "text_detection.jpg")
    
    os.makedirs(output_dir, exist_ok=True)
    
    if not os.path.exists(input_path):
        print(f"错误: 输入图片不存在 - {input_path}")
        print(f"请检查文件名拼写！")
        return
    
    # 其余处理代码保持不变...
    img = cv2.imread(input_path)
    if img is None:
        print("错误: 无法读取图片")
        return
    
    # 文字检测流程
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    _, binary = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    kernel = np.ones((3, 3), np.uint8)
    dilated = cv2.dilate(binary, kernel, iterations=2)
    contours, _ = cv2.findContours(dilated, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    result = img.copy()
    for contour in contours:
        if cv2.contourArea(contour) > 50:
            cv2.drawContours(result, [contour], -1, (0, 0, 255), 2)
    
    cv2.imwrite(output_path, result)
    print(f"文字检测结果已保存: {output_path}")
    
    cv2.imshow('Text Detection Result', result)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()