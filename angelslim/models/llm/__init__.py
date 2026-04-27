# Copyright 2025 Tencent Inc. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

# Each `from .X import Y` is wrapped in try/except so that AngelSlim's
# package-level import does not fail when the user's transformers version
# lacks one of the model modules (e.g. hy_v3 is 5.6+; we run on 4.57.1 to
# satisfy sglang's pin and keep the eagle3 modeling file's 4.x APIs working).
# The Eagle3 inference path used by benchmark_eagle.py does not need any of
# these wrappers.
def _safe_import(name):
    try:
        __import__(__name__ + "." + name, fromlist=["*"])
    except (ImportError, AttributeError):
        pass

for _m in ("deepseek", "glm", "hunyuan_dense", "hunyuan_moe",
           "hunyuan_v3_moe", "kimi_k2", "llama", "qwen", "seed_oss"):
    _safe_import(_m)
