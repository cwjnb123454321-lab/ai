# ==========================================================
# AI-Agent v7
# Part 1
# Core System / Security / Workspace / Task Control
# ==========================================================

import os
import json
import time
import signal
import threading
from pathlib import Path


# ==========================================================
# 基础配置
# ==========================================================

VERSION = "AI-Agent v7"


WORKSPACE = Path(
    r"C:\AI_Workspace"
)


PROJECT_DIR = WORKSPACE / "projects"

MEMORY_DIR = WORKSPACE / "memory"

LOG_DIR = WORKSPACE / "logs"

OUTPUT_DIR = WORKSPACE / "output"



for folder in [

    WORKSPACE,
    PROJECT_DIR,
    MEMORY_DIR,
    LOG_DIR,
    OUTPUT_DIR

]:

    folder.mkdir(
        parents=True,
        exist_ok=True
    )



# ==========================================================
# 日志系统
# ==========================================================


def log(message, tag="SYSTEM"):


    text = f"""

[{tag}]
{message}

"""


    print(text)


    try:

        with open(

            LOG_DIR / "agent.log",

            "a",

            encoding="utf-8"

        ) as f:

            f.write(text)


    except:

        pass





# ==========================================================
# 全局状态
# ==========================================================


TASK_RUNNING = False

TASK_PAUSED = False


CURRENT_TASK = ""





# ==========================================================
# ESC取消系统
# ==========================================================


def cancel_task():


    global TASK_RUNNING


    TASK_RUNNING = False


    log(

        "当前任务已取消",

        "CONTROL"

    )





def keyboard_listener():


    try:


        import keyboard



        while True:


            keyboard.wait("esc")


            if TASK_RUNNING:

                cancel_task()



    except Exception:


        pass





threading.Thread(

    target=keyboard_listener,

    daemon=True

).start()





# ==========================================================
# Ctrl+C退出
# ==========================================================


def shutdown(sig, frame):


    log(

        "Agent关闭",

        "SYSTEM"

    )


    exit()



signal.signal(

    signal.SIGINT,

    shutdown

)





# ==========================================================
# 权限系统
# ==========================================================


print(f"""

=========================================

{VERSION}


初始化完成


工作区域:

{WORKSPACE}


=========================================

""")


permission=input(

"""

开启AI电脑操作权限?

Y/N:

"""

).lower().strip()



CONTROL_ENABLED = (

    permission == "y"

)



if CONTROL_ENABLED:


    log(

        "电脑操作权限开启",

        "SECURITY"

    )


else:


    log(

        "仅聊天模式",

        "SECURITY"

    )





# ==========================================================
# 沙箱
# ==========================================================


def safe_path(path):


    p = Path(path)



    if not p.is_absolute():


        p = WORKSPACE / p



    p = p.resolve()


    root = WORKSPACE.resolve()



    if root not in p.parents and p != root:


        raise PermissionError(

            "禁止访问工作区之外的文件"

        )



    return p





# ==========================================================
# 基础状态
# ==========================================================


def agent_status():


    return {


        "version":

        VERSION,


        "workspace":

        str(WORKSPACE),


        "task":

        CURRENT_TASK,


        "running":

        TASK_RUNNING


    }




log(

json.dumps(

agent_status(),

ensure_ascii=False,

indent=2

),

"STATUS"

)# ==========================================================
# AI-Agent v7
# Part 2
# File System / Project Analyzer / Environment
# ==========================================================

import subprocess
import shutil



# ==========================================================
# 文件系统
# ==========================================================


def create_file(path, content=""):


    if not CONTROL_ENABLED:

        return "权限不足"



    try:


        file = safe_path(path)



        file.parent.mkdir(

            parents=True,

            exist_ok=True

        )



        file.write_text(

            content,

            encoding="utf-8"

        )



        log(

            f"创建文件:\n{file}",

            "FILE"

        )


        return "创建成功"



    except Exception as e:


        return str(e)






def read_file(path):


    if not CONTROL_ENABLED:

        return "权限不足"



    try:


        file=safe_path(path)



        data=file.read_text(

            encoding="utf-8"

        )


        log(

            f"读取:\n{file}",

            "FILE"

        )


        return data



    except Exception as e:


        return str(e)






def edit_file(path, content):


    return create_file(

        path,

        content

    )






def list_files(path="."):


    try:


        folder=safe_path(path)



        result=[]



        for item in folder.rglob("*"):


            if item.is_file():


                result.append(

                    str(

                        item.relative_to(

                            WORKSPACE

                        )

                    )

                )


        return "\n".join(result)



    except Exception as e:


        return str(e)





# ==========================================================
# 项目系统
# ==========================================================


def create_project(name):


    if not CONTROL_ENABLED:

        return "权限不足"



    project=PROJECT_DIR/name



    structure=[


        "src",

        "tests",

        "docs",

        "config"


    ]



    for folder in structure:


        (project/folder).mkdir(

            parents=True,

            exist_ok=True

        )



    state={


        "name":

        name,


        "created":

        time.strftime(

            "%Y-%m-%d %H:%M:%S"

        ),


        "status":

        "initialized"

    }



    (project/"project.json").write_text(

        json.dumps(

            state,

            ensure_ascii=False,

            indent=2

        ),

        encoding="utf-8"

    )



    log(

        f"项目创建:\n{project}",

        "PROJECT"

    )



    return str(project)






def scan_project(path):


    try:


        project=safe_path(path)



        result={


            "path":

            str(project),


            "files":[],

            "languages":set(),

            "framework":[]

        }



        for file in project.rglob("*"):


            if file.is_file():


                result["files"].append(

                    str(

                        file.relative_to(

                            project

                        )

                    )

                )


                suffix=file.suffix



                if suffix==".py":

                    result["languages"].add(

                        "Python"

                    )


                elif suffix in [

                    ".js",

                    ".ts"

                ]:

                    result["languages"].add(

                        "JavaScript"

                    )


                elif suffix==".java":

                    result["languages"].add(

                        "Java"

                    )



        result["languages"]=list(

            result["languages"]

        )


        return json.dumps(

            result,

            ensure_ascii=False,

            indent=2

        )



    except Exception as e:


        return str(e)





# ==========================================================
# 环境管理
# ==========================================================


def detect_environment():


    env={


        "Python":

        shutil.which("python"),


        "Pip":

        shutil.which("pip"),


        "Git":

        shutil.which("git"),


        "Node":

        shutil.which("node"),


        "NPM":

        shutil.which("npm"),


        "Java":

        shutil.which("java")


    }


    return json.dumps(

        env,

        ensure_ascii=False,

        indent=2

    )






def install_package(package):


    if not CONTROL_ENABLED:

        return "权限不足"



    log(

        f"安装依赖:\n{package}",

        "PACKAGE"

    )



    try:


        result=subprocess.run(

            [

                "pip",

                "install",

                package

            ],

            capture_output=True,

            text=True

        )



        return (

            result.stdout

            +

            result.stderr

        )



    except Exception as e:


        return str(e)






def run_command(command):


    if not CONTROL_ENABLED:

        return "权限不足"



    blacklist=[

        "format",

        "shutdown",

        "diskpart",

        "reg delete"

    ]



    for item in blacklist:


        if item in command.lower():

            return "危险命令禁止"




    log(

        command,

        "COMMAND"

    )



    try:


        result=subprocess.run(

            command,

            shell=True,

            capture_output=True,

            text=True

        )


        return (

            result.stdout

            +

            result.stderr

        )



    except Exception as e:


        return str(e)# ==========================================================
# AI-Agent v7
# Part 3
# Browser + Tool Registry
# ==========================================================


# ==========================================================
# 浏览器控制
# ==========================================================


BROWSER = None
PAGE = None
PLAYWRIGHT = None



def browser_init():


    global PLAYWRIGHT


    try:


        from playwright.sync_api import sync_playwright


        PLAYWRIGHT = sync_playwright().start()


        return "Playwright加载成功"



    except Exception as e:


        return str(e)





def browser_start(url="https://www.google.com"):


    global BROWSER
    global PAGE


    if not CONTROL_ENABLED:

        return "权限不足"



    try:


        if PLAYWRIGHT is None:

            result=browser_init()

            log(

                result,

                "BROWSER"

            )



        BROWSER=PLAYWRIGHT.chromium.launch(

            headless=False

        )


        PAGE=BROWSER.new_page()


        PAGE.goto(url)



        log(

            f"打开网页:\n{url}",

            "BROWSER"

        )


        return "浏览器启动完成"



    except Exception as e:


        return str(e)





def browser_open(url):


    if PAGE is None:

        return "浏览器未启动"



    PAGE.goto(url)


    return "网页打开完成"





def browser_click(selector):


    if PAGE is None:

        return "浏览器未启动"



    try:


        PAGE.click(selector)


        return "点击完成"



    except Exception as e:


        return str(e)






def browser_input(selector,text):


    if PAGE is None:

        return "浏览器未启动"



    try:


        PAGE.fill(

            selector,

            text

        )


        return "输入完成"



    except Exception as e:


        return str(e)






def browser_title():


    if PAGE is None:

        return "浏览器未启动"



    return PAGE.title()






def browser_screenshot(name="screen.png"):


    if PAGE is None:

        return "浏览器未启动"



    try:


        path=OUTPUT_DIR/name



        PAGE.screenshot(

            path=str(path)

        )



        return str(path)



    except Exception as e:


        return str(e)





# ==========================================================
# 工具注册系统
# ==========================================================


TOOLS={}




def register_tool(name, func, description):


    TOOLS[name]={


        "function":

        func,


        "description":

        description


    }





def show_tools():


    result=[]


    for name,data in TOOLS.items():


        result.append(

            f"{name}: {data['description']}"

        )


    return "\n".join(result)






# ==========================================================
# 注册工具
# ==========================================================


register_tool(

    "create_file",

    create_file,

    "创建文件"

)



register_tool(

    "read_file",

    read_file,

    "读取文件"

)



register_tool(

    "edit_file",

    edit_file,

    "修改文件"

)



register_tool(

    "list_files",

    list_files,

    "查看文件列表"

)



register_tool(

    "create_project",

    create_project,

    "创建软件项目"

)



register_tool(

    "scan_project",

    scan_project,

    "分析已有项目"

)



register_tool(

    "detect_environment",

    detect_environment,

    "检测开发环境"

)



register_tool(

    "install_package",

    install_package,

    "安装依赖"

)



register_tool(

    "run_command",

    run_command,

    "执行命令"

)



register_tool(

    "browser_start",

    browser_start,

    "启动浏览器"

)



register_tool(

    "browser_open",

    browser_open,

    "打开网页"

)



register_tool(

    "browser_click",

    browser_click,

    "点击网页"

)



register_tool(

    "browser_input",

    browser_input,

    "输入内容"

)



register_tool(

    "browser_screenshot",

    browser_screenshot,

    "网页截图"

)




log(

show_tools(),

"TOOLS"

)# ==========================================================
# AI-Agent v7
# Part 4
# GPT Core + Agent Loop + Memory
# ==========================================================

from openai import OpenAI



# ==========================================================
# 模型设置
# ==========================================================


print("""
=================================

选择模型

1  GPT-5.6 Sol
2  GPT-5.6 Terra
3  GPT-5.6 Liana

=================================
""")


MODELS={

    "1":"gpt-5.6-sol",

    "2":"gpt-5.6-terra",

    "3":"gpt-5.6-liana"

}



while True:

    choice=input("选择:")

    if choice in MODELS:

        MODEL=MODELS[choice]

        break





# ==========================================================
# API配置
# ==========================================================


API_KEY=os.getenv(
    "OPENAI_API_KEY"
)


BASE_URL=os.getenv(
    "OPENAI_BASE_URL"
)



if not API_KEY:


    print(
"""
没有找到 OPENAI_API_KEY

请设置环境变量：

OPENAI_API_KEY

例如：

setx OPENAI_API_KEY "你的key"

"""
    )

    exit()



client=OpenAI(

    api_key=API_KEY,

    base_url=BASE_URL

)





# ==========================================================
# 工具转换
# ==========================================================


def generate_tools():


    result=[]


    for name,data in TOOLS.items():


        result.append({

            "type":

            "function",


            "function":

            {

                "name":

                name,


                "description":

                data["description"],


                "parameters":

                {

                    "type":

                    "object",


                    "properties":

                    {}

                }

            }

        })


    return result





# ==========================================================
# 长期记忆
# ==========================================================


def save_memory(text):


    file=MEMORY_DIR/"memory.json"



    data=[]


    if file.exists():

        try:

            data=json.loads(

                file.read_text(

                    encoding="utf-8"

                )

            )

        except:

            data=[]




    data.append({

        "time":

        time.strftime(

            "%Y-%m-%d %H:%M:%S"

        ),


        "content":

        text

    })



    file.write_text(

        json.dumps(

            data,

            ensure_ascii=False,

            indent=2

        ),

        encoding="utf-8"

    )



    log(

        "记忆已保存",

        "MEMORY"

    )






def memory_confirm(summary):


    print("""

=================================

任务完成


发现长期信息：

%s


是否保存？

Y 保存
N 不保存

=================================

""" % summary)



    answer=input("> ")



    if answer.lower()=="y":

        save_memory(summary)

        return "已保存"



    return "未保存"






# ==========================================================
# Agent提示
# ==========================================================


SYSTEM_PROMPT="""

你是一个Windows本地AI软件工程Agent。


你的能力：

- 创建软件
- 编写代码
- 修改文件
- 分析项目
- 配置环境
- 使用浏览器测试


规则：

1.
所有文件只能操作：

C:\\AI_Workspace


2.
需要电脑操作时必须调用工具。


3.
执行任务前先规划。


4.
任务完成后输出简短总结。


5.
不要输出隐藏思考过程。

只输出：

计划
执行状态
结果

"""





messages=[

{

"role":

"system",

"content":

SYSTEM_PROMPT

}

]





# ==========================================================
# Agent循环
# ==========================================================


print("""
=================================

AI-Agent v7 已启动

输入 exit 退出

ESC取消任务

=================================
""")





while True:


    user=input("\n你: ")



    if user.lower()=="exit":

        break



    messages.append({

        "role":

        "user",

        "content":

        user

    })



    TASK_RUNNING=True


    summary=""



    while TASK_RUNNING:


        try:


            response=client.chat.completions.create(

                model=MODEL,

                messages=messages,

                tools=generate_tools()

            )



            msg=response.choices[0].message




            # --------------------------
            # 工具调用
            # --------------------------


            if msg.tool_calls:


                messages.append({

                    "role":

                    "assistant",

                    "tool_calls":

                    msg.tool_calls

                })



                for call in msg.tool_calls:



                    if not TASK_RUNNING:

                        break



                    name=call.function.name



                    args=json.loads(

                        call.function.arguments

                    )



                    print(

f"""
==========================

调用工具:

{name}


参数:

{args}

==========================
"""
                    )



                    try:


                        result=TOOLS[name]["function"](

                            **args

                        )


                    except Exception as e:


                        result=str(e)



                    print(

"结果:",

result

                    )



                    messages.append({

                        "role":

                        "tool",


                        "tool_call_id":

                        call.id,


                        "content":

                        str(result)

                    })



                continue





            # --------------------------
            # AI回复
            # --------------------------


            print(

"\nAI:",

msg.content

            )



            summary=msg.content



            messages.append({

                "role":

                "assistant",

                "content":

                msg.content

            })


            TASK_RUNNING=False




        except Exception as e:


            print(

                "错误:",

                e

            )


            TASK_RUNNING=False





    # 任务结束询问记忆

    if summary:


        memory_confirm(summary)