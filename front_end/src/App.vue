<template>
  <div class="app">
    <div class="header">
      <h1>PDF Invoice Processor</h1>
      <p>Upload your PDF invoice to receive an Excel file</p>
    </div>
    
    <div class="upload-container">
      <form @submit.prevent="handleSubmit" class="upload-form">
        <div class="file-input-wrapper">
          <input 
            type="file" 
            accept=".pdf" 
            @change="handleFileChange" 
            required 
            class="file-input"
          />
        </div>
        <button type="submit" :disabled="loading" class="upload-btn">
          {{ loading ? 'Processing...' : 'Upload PDF' }}
        </button>
      </form>

      <div v-if="error" class="error-message">
        {{ error }}
      </div>

      <div v-if="downloadUrl" class="download-section">
        <h3>✅ Processing Complete!</h3>
        <a :href="downloadUrl" download="processed_invoice.xlsx" class="download-btn">
          📥 Download Excel File
        </a>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';

const file = ref(null);
const loading = ref(false);
const downloadUrl = ref(null);
const error = ref('');

const handleFileChange = (e) => {
  file.value = e.target.files[0];
  error.value = ''; // Clear previous errors
};

const handleSubmit = async () => {
  if (!file.value) {
    error.value = 'Please select a PDF file';
    return;
  }

  // Validate file type
  if (file.value.type !== 'application/pdf') {
    error.value = 'Please select a valid PDF file';
    return;
  }

  loading.value = true;
  error.value = '';
  downloadUrl.value = null;

  const formData = new FormData();
  formData.append('file', file.value);

  try {
    const response = await fetch('http://127.0.0.1:8000/upload', {
      method: 'POST',
      body: formData,
    });

    if (response.ok) {
      const blob = await response.blob();
      downloadUrl.value = URL.createObjectURL(blob);
    } else {
      error.value = 'Upload failed: ' + response.statusText;
    }
  } catch (err) {
    error.value = 'Error: ' + err.message;
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.app {
  max-width: 600px;
  margin: 0 auto;
  padding: 2rem;
  font-family: Arial, sans-serif;
}

.header {
  text-align: center;
  margin-bottom: 2rem;
}

.header h1 {
  color: #333;
  margin-bottom: 0.5rem;
}

.header p {
  color: #666;
}

.upload-container {
  background: #f8f9fa;
  padding: 2rem;
  border-radius: 8px;
  border: 2px dashed #ddd;
}

.upload-form {
  display: flex;
  flex-direction: column;
  gap: 1rem;
  align-items: center;
}

.file-input-wrapper {
  width: 100%;
}

.file-input {
  width: 100%;
  padding: 0.5rem;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.upload-btn {
  background: #007bff;
  color: white;
  border: none;
  padding: 0.75rem 2rem;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1rem;
  transition: background 0.3s;
}

.upload-btn:hover:not(:disabled) {
  background: #0056b3;
}

.upload-btn:disabled {
  background: #6c757d;
  cursor: not-allowed;
}

.error-message {
  color: #dc3545;
  background: #f8d7da;
  padding: 0.75rem;
  border-radius: 4px;
  margin-top: 1rem;
  border: 1px solid #f5c6cb;
}

.download-section {
  text-align: center;
  margin-top: 2rem;
  padding: 1.5rem;
  background: #d4edda;
  border-radius: 8px;
  border: 1px solid #c3e6cb;
}

.download-section h3 {
  color: #155724;
  margin-bottom: 1rem;
}

.download-btn {
  display: inline-block;
  background: #28a745;
  color: white;
  padding: 0.75rem 1.5rem;
  text-decoration: none;
  border-radius: 4px;
  transition: background 0.3s;
}

.download-btn:hover {
  background: #218838;
}
</style>