#!/bin/bash
# 服务器清空后重建渲染环境。用法：bash 恢复.sh <新的暂存目录>      约需 5 GB 空间，可重复运行。
set -e
S=$(mkdir -p "$1" && cd "$1" && pwd); H=$(cd "$(dirname "$0")" && pwd); G=$(cd "$H/../../tools" && pwd)
cd "$S"; mkdir -p assets/prints pv out/bw src tst plan deps
mkdir -p assets/textures; cp -n "$H"/素材备份/textures/* assets/textures/; cp -n "$H"/素材备份/prints/* assets/prints/; gzip -dc "$H/素材备份/bodies.json.gz" > assets/bodies.json
cp -rn "$H"/素材备份/脚本/* .; cp -n "$H"/工具/暂存脚本/* src/; cp -n "$H"/工具/{prev.sh,autosave2.sh} .; cp -n "$H"/工具/finals.py src/; cp -n "$H"/工具/{install,fill,ph,blk}.py "$H"/工具/pack.sh tst/
grep -rlF /tmp/claude-0/s/546979038065/scratchpad --include='*.py' --include='*.sh' --include='*.mjs' . 2>/dev/null | grep -v '^./venv' | xargs -r sed -i "s#/tmp/claude-0/s/546979038065/scratchpad#$S#g"
[ -x venv/bin/python ] || python3 -m venv venv
venv/bin/pip install -q bpy==5.3.1 &
python3 -m pip install -q --target deps/numpy numpy==2.5.5 scipy==1.18.1 OpenEXR==3.5.5 &
python3 -m pip install -q --target deps/img pillow==13.0.0 &
python3 -m pip install -q --target deps/requests requests==2.34.2 &
python3 -I "$H/素材清单/下载贴图.py" assets "$H/素材清单/贴图_polyhaven.txt" &
python3 -I "$H/素材清单/下载模型.py" assets "$H/素材清单/模型.txt" &
for j in $(jobs -p); do wait $j; done
R=$(cd "$G/../.." && pwd); grep -rlF /home/user/machine_vision-test --include='*.py' --include='*.sh' --include='*.mjs' src tst plan *.sh 2>/dev/null | xargs -r sed -i "s#/home/user/machine_vision-test#$R#g"
(cd "$G/../web" && [ -d node_modules ] || npm ci --silent)
for f in opentype/inter/InterDisplay-Black.otf truetype/wqy/wqy-zenhei.ttc truetype/jetbrains-mono/JetBrainsMono-Bold.ttf truetype/crosextra/Carlito-BoldItalic.ttf truetype/dejavu/DejaVuSans-Bold.ttf; do [ -f /usr/share/fonts/$f ] || echo "缺字体：$f（用 apt 装）"; done
echo "好了。试一张：cd $S && ./prev.sh -d h_wait2"
