package com.example.fashionai.client;

import com.example.fashionai.config.OllamaConfig;
import com.example.fashionai.dto.OllamaRequest;
import com.example.fashionai.dto.OllamaResponse;
import com.fasterxml.jackson.databind.ObjectMapper;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.apache.hc.client5.http.classic.methods.HttpPost;
import org.apache.hc.client5.http.config.RequestConfig;
import org.apache.hc.client5.http.impl.classic.CloseableHttpClient;
import org.apache.hc.client5.http.impl.classic.CloseableHttpResponse;
import org.apache.hc.client5.http.impl.classic.HttpClients;
import org.apache.hc.core5.http.io.entity.StringEntity;
import org.apache.hc.core5.util.Timeout;
import org.springframework.stereotype.Component;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.util.List;
import java.util.concurrent.TimeUnit;

@Slf4j
@Component
@RequiredArgsConstructor
public class OllamaClient {

    private final OllamaConfig ollamaConfig;
    private final ObjectMapper objectMapper = new ObjectMapper();

    public OllamaResponse analyzeImages(List<String> base64Images, String prompt) throws IOException {
        log.info("Sending request to Ollama with {} images", base64Images.size());
        
        OllamaRequest request = OllamaRequest.builder()
                .model(ollamaConfig.getModel())
                .prompt(prompt)
                .images(base64Images)
                .stream(false)
                .temperature(0.7)
                .build();

        String jsonRequest = objectMapper.writeValueAsString(request);
        log.debug("Request payload: {}", jsonRequest);

        RequestConfig requestConfig = RequestConfig.custom()
                .setResponseTimeout(Timeout.of(ollamaConfig.getTimeout(), TimeUnit.MILLISECONDS))
                .setConnectionRequestTimeout(Timeout.of(30, TimeUnit.SECONDS))
                .build();

        try (CloseableHttpClient httpClient = HttpClients.custom()
                .setDefaultRequestConfig(requestConfig)
                .build()) {

            HttpPost httpPost = new HttpPost(ollamaConfig.getBaseUrl() + "/api/generate");
            httpPost.setHeader("Content-Type", "application/json");
            httpPost.setEntity(new StringEntity(jsonRequest, StandardCharsets.UTF_8));

            try (CloseableHttpResponse response = httpClient.execute(httpPost)) {
                int statusCode = response.getCode();
                log.info("Ollama API response status: {}", statusCode);

                if (statusCode == 200) {
                    String responseBody = new String(
                            response.getEntity().getContent().readAllBytes(), 
                            StandardCharsets.UTF_8
                    );
                    log.debug("Response body: {}", responseBody);
                    
                    OllamaResponse ollamaResponse = objectMapper.readValue(responseBody, OllamaResponse.class);
                    return ollamaResponse;
                } else {
                    throw new IOException("Ollama API returned status: " + statusCode);
                }
            }
        }
    }

    public boolean isHealthy() {
        try {
            RequestConfig requestConfig = RequestConfig.custom()
                    .setResponseTimeout(Timeout.of(5, TimeUnit.SECONDS))
                    .build();

            try (CloseableHttpClient httpClient = HttpClients.custom()
                    .setDefaultRequestConfig(requestConfig)
                    .build()) {

                HttpPost httpPost = new HttpPost(ollamaConfig.getBaseUrl() + "/api/tags");
                
                try (CloseableHttpResponse response = httpClient.execute(httpPost)) {
                    return response.getCode() == 200;
                }
            }
        } catch (Exception e) {
            log.error("Ollama health check failed", e);
            return false;
        }
    }
}

