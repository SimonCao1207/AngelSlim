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

def _safe_import(name):
    try:
        __import__(__name__ + "." + name, fromlist=["*"])
    except (ImportError, AttributeError):
        pass

for _m in ("hunyuan_vl", "qwen3_5", "qwen3_vl", "qwen3_vl_moe", "qwen_vl"):
    _safe_import(_m)
