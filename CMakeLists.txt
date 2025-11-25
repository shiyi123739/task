cmake_minimum_required(VERSION 3.10)
project(ImageProcessingTasks)

# 设置C++标准
set(CMAKE_CXX_STANDARD 11)

# 查找Python
find_package(Python3 REQUIRED COMPONENTS Interpreter)

# 设置Python可执行文件
set(PYTHON_EXECUTABLE ${Python3_EXECUTABLE})

# 设置源文件目录
set(SRC_DIR ${CMAKE_SOURCE_DIR}/src)

# 任务1: 转换为灰度图
add_custom_target(task1
    COMMAND ${PYTHON_EXECUTABLE} ${SRC_DIR}/task1_grayscale.py
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running task1: Convert to grayscale"
)

# 任务2: 白色背景变黑色
add_custom_target(task2
    COMMAND ${PYTHON_EXECUTABLE} ${SRC_DIR}/task2_white_to_black.py
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running task2: White background to black"
)

# 任务3: 单RGB通道输出
add_custom_target(task3
    COMMAND ${PYTHON_EXECUTABLE} ${SRC_DIR}/task3_single_rgb.py
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running task3: Single RGB channel output"
)

# 任务4: 文字检测并用红线圈出
add_custom_target(task4
    COMMAND ${PYTHON_EXECUTABLE} ${SRC_DIR}/task4_text_detection.py
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running task4: Text detection with red circles"
)

# 任务5: 图片旋转45度
add_custom_target(task5
    COMMAND ${PYTHON_EXECUTABLE} ${SRC_DIR}/task5_rotate.py
    WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
    COMMENT "Running task5: Image rotation 45 degrees"
)

# 所有任务
add_custom_target(all_tasks
    DEPENDS task1 task2 task3 task4 task5
    COMMENT "Running all image processing tasks"
)