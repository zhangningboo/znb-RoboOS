```shell
$ uv venv .venv-znb-RoboOS -p 3.10
$ source .venv-znb-RoboOS/bin/activate
$ uv pip install GitPython
$ uv pip install --no-build-isolation \
  "flag-scale @ git+https://github.com/FlagOpen/FlagScale@35c2739248ba4edbff22811b301baecdea483f63"
$ uv pip install -r requirements.txt

# 安装redis
$ podman pull registry.cn-hangzhou.aliyuncs.com/zhangningboo/redis:6-alpine
$ podman run -d \
    --restart=unless-stopped \
    --network=host \
    --user 1000:1000 \
    --name redis \
    -e TZ=Asia/Shanghai \
    registry.cn-hangzhou.aliyuncs.com/zhangningboo/redis:6-alpine

# 不使用外部模型的情况下，可以启动fake_openai_server
$ python fake_openai_server.py

# 启动master
$ python master/run.py

# 启动slaver
$ python slaver/run.py

# 启动页面
$ python gradio_ui.py

# 浏览器打开地址： http://localhost:7861

```

