package com.example.fashionai.service;

import com.example.fashionai.client.OllamaClient;
import com.example.fashionai.dto.OllamaResponse;
import com.example.fashionai.dto.OutfitRecommendationResponse;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.util.ArrayList;
import java.util.Base64;
import java.util.List;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

@Slf4j
@Service
@RequiredArgsConstructor
public class OutfitRecommendationService {

    private final OllamaClient ollamaClient;
    private final FashionKnowledgeService knowledgeService;

    public OutfitRecommendationResponse recommendOutfit(MultipartFile[] images) {
        try {
            // Convert images to base64 and collect image names
            List<String> base64Images = new ArrayList<>();
            List<String> imageNames = new ArrayList<>();
            
            for (int i = 0; i < images.length; i++) {
                MultipartFile image = images[i];
                String base64 = Base64.getEncoder().encodeToString(image.getBytes());
                base64Images.add(base64);
                
                // Get clean filename without extension
                String filename = image.getOriginalFilename();
                if (filename != null) {
                    filename = filename.replaceAll("\\.[^.]+$", ""); // Remove extension
                    imageNames.add(String.format("Resim %d (%s)", i + 1, filename));
                } else {
                    imageNames.add(String.format("Resim %d", i + 1));
                }
            }

            // Create prompt for the AI with image names
            String prompt = createOutfitRecommendationPrompt(imageNames);
            
            log.info("Analyzing {} images with Ollama AI", images.length);
            log.info("Image names: {}", imageNames);
            
            // Call Ollama API
            OllamaResponse ollamaResponse = ollamaClient.analyzeImages(base64Images, prompt);
            
            // Parse the response
            String aiResponse = ollamaResponse.getResponse();
            log.info("AI Response: {}", aiResponse);
            
            // Extract recommendations
            List<String> selectedItems = extractSelectedItems(aiResponse, imageNames);
            
            return OutfitRecommendationResponse.builder()
                    .success(true)
                    .recommendation(aiResponse)
                    .selectedItems(selectedItems)
                    .reasoning(extractReasoning(aiResponse))
                    .build();
                    
        } catch (IOException e) {
            log.error("Error communicating with Ollama", e);
            return OutfitRecommendationResponse.builder()
                    .success(false)
                    .error("AI servisi ile iletişim kurulamadı: " + e.getMessage())
                    .build();
        } catch (Exception e) {
            log.error("Error processing outfit recommendation", e);
            return OutfitRecommendationResponse.builder()
                    .success(false)
                    .error("İşlem sırasında hata oluştu: " + e.getMessage())
                    .build();
        }
    }

    private String createOutfitRecommendationPrompt(List<String> imageNames) {
        StringBuilder imageList = new StringBuilder();
        for (String imageName : imageNames) {
            imageList.append("\n- ").append(imageName);
        }
        
        // RAG: Bilgi bankasından context ekle
        String enhancedContext = knowledgeService.buildEnhancedContext("");
        
        return String.format(
            "Sen uzman bir moda danışmanısın. Aşağıdaki moda bilgi bankasını kullanarak öneride bulun:\n\n" +
            "%s\n" +
            "=== KULLANICI GÖRSELLERİ ===\n" +
            "Sana %d kıyafet görseli gösteriliyor:%s" +
            "\n\nBu görsellerdeki pantolonlar ve gömlekler (veya diğer üstler) arasından EN UYGUN kombinasyonu öner." +
            "\n\nÖNEMLİ KURALLAR:" +
            "\n- Yukarıdaki bilgi bankasındaki renk uyumu kurallarını TAKİP ET" +
            "\n- Stil kurallarına DİKKAT ET" +
            "\n- Sık yapılan hatalardan KAÇIN" +
            "\n\nCevabını Türkçe olarak şu formatta ver:" +
            "\n\n1. SEÇİLEN KIYAFETLER:" +
            "\n   - Hangi resimleri seçtin? (Resim numaralarıyla belirt)" +
            "\n\n2. KOMBİN ÖNERİSİ:" +
            "\n   - Bu kombin ile nasıl bir stil elde edilir?" +
            "\n   - Hangi ortamlarda giyilebilir?" +
            "\n\n3. NEDEN BU KOMBİN:" +
            "\n   - Renk uyumu açıklaması (bilgi bankasına göre)" +
            "\n   - Stil uyumu açıklaması" +
            "\n   - Diğer profesyonel öneriler" +
            "\n\n4. UYARILAR:" +
            "\n   - Bu kombinle ne KAÇINILMALI" +
            "\n\nDoğal ve samimi bir dil kullan. Spesifik ol.",
            enhancedContext,
            imageNames.size(),
            imageList.toString()
        );
    }

    private List<String> extractSelectedItems(String response, List<String> imageNames) {
        List<String> items = new ArrayList<>();
        
        // Try to find patterns like "Resim 1", "Image 1", etc.
        Pattern pattern = Pattern.compile("(?i)(resim|image)\\s*(\\d+)", Pattern.CASE_INSENSITIVE);
        Matcher matcher = pattern.matcher(response);
        
        while (matcher.find()) {
            int imageIndex = Integer.parseInt(matcher.group(2)) - 1;
            if (imageIndex >= 0 && imageIndex < imageNames.size()) {
                items.add(imageNames.get(imageIndex));
            } else {
                items.add(matcher.group(0));
            }
        }
        
        // If no items found, return all image names
        if (items.isEmpty()) {
            items.addAll(imageNames);
        }
        
        return items;
    }

    private String extractReasoning(String response) {
        // Try to extract the reasoning section
        String[] sections = response.split("(?i)neden|why|reasoning");
        if (sections.length > 1) {
            return sections[1].trim();
        }
        
        return response;
    }
}

