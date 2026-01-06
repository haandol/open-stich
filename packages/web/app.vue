<template>
  <div class="min-h-screen bg-gray-100 p-8">
    <div class="max-w-4xl mx-auto">
      <h1 class="text-3xl font-bold mb-8 text-center">Stich - AI UI Generator</h1>

      <!-- Input Section -->
      <div class="bg-white rounded-lg shadow p-6 mb-8">
        <textarea
          v-model="prompt"
          class="w-full h-24 p-3 border rounded-lg resize-none focus:ring-2 focus:ring-blue-500 focus:border-transparent"
          placeholder="예: 모바일 쇼핑 앱 상품 목록 화면"
          @keydown.meta.enter="generateUI"
          @keydown.ctrl.enter="generateUI"
        />
        <button
          @click="generateUI"
          :disabled="loading || !prompt.trim()"
          class="mt-4 w-full bg-blue-600 text-white py-3 rounded-lg font-medium hover:bg-blue-700 disabled:bg-gray-400 disabled:cursor-not-allowed"
        >
          {{ loading ? "생성 중..." : "생성" }}
        </button>
        <p v-if="error" class="mt-2 text-red-600 text-sm">{{ error }}</p>
      </div>

      <!-- Preview Canvas -->
      <div v-if="html" class="bg-white rounded-lg shadow p-6">
        <div class="flex justify-between items-center mb-4">
          <h2 class="text-xl font-semibold">미리보기</h2>
          <button
            @click="copyCode"
            class="text-sm bg-gray-200 px-3 py-1 rounded hover:bg-gray-300"
          >
            {{ copied ? "복사됨!" : "코드 복사" }}
          </button>
        </div>
        <iframe
          :srcdoc="html"
          class="w-full h-[600px] border rounded-lg bg-white"
          sandbox="allow-scripts"
        />
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
const config = useRuntimeConfig();
const prompt = ref("");
const html = ref("");
const loading = ref(false);
const error = ref("");
const copied = ref(false);

async function generateUI() {
  if (!prompt.value.trim() || loading.value) return;
  
  loading.value = true;
  error.value = "";
  html.value = "";

  try {
    const res = await fetch(`${config.public.apiBase}/api/design-ui`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ prompt: prompt.value }),
    });

    if (!res.ok) throw new Error();

    const reader = res.body?.getReader();
    if (!reader) throw new Error();

    const decoder = new TextDecoder();
    while (true) {
      const { done, value } = await reader.read();
      if (done) break;
      html.value += decoder.decode(value, { stream: true });
    }
  } catch {
    error.value = "UI 생성에 실패했습니다. 다시 시도해주세요.";
  } finally {
    loading.value = false;
  }
}

async function copyCode() {
  await navigator.clipboard.writeText(html.value);
  copied.value = true;
  setTimeout(() => (copied.value = false), 2000);
}
</script>
