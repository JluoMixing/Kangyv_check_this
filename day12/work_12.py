
import os
import sys
import shutil

def check_the_file(file_path):
    if os.path.exists(file_path) and os.path.isfile(file_path):
        return True
    else:
        print(f"{file_path}文件路径不存在或非文件")
        return False


def check_the_type(unpack_type):
    type_list = ["zip","rar"]
    if un_pack not in type_list:
        print(f"输入的解压类型不支持")
        return False
    else:
        return True



def un_pack(file_path, target_path=None, unpack_type=None):
    if not target_path:
        target_path = file_path.rsplit('.',1)[0]

    if not unpack_type:
        if not check_the_type(unpack_type):
            return False
    

    if check_the_file(file_path):
        try:
            shutil.unpack_archive(file_path, target_path, format=type)
        except Exception as e:
            print(e)
    else:
        print("请检查路径")



if __name__ == "__main__":

    args = sys.argv[1:]
    if len(args) < 1 or len(args) > 3:
        print("参数长度有误")
    else:
    
        un_pack(*args)
    


        
