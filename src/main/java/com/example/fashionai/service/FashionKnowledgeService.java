package com.example.fashionai.service;

import com.example.fashionai.model.FashionKnowledge;
import com.google.gson.Gson;
import jakarta.annotation.PostConstruct;
import lombok.extern.slf4j.Slf4j;
import org.springframework.core.io.ClassPathResource;
import org.springframework.stereotype.Service;

import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.List;
import java.util.stream.Collectors;

@Slf4j
@Service
public class FashionKnowledgeService {

    private FashionKnowledge knowledgeBase;
    private final Gson gson = new Gson();

    @PostConstruct
    public void init() {
        try {
            ClassPathResource resource = new ClassPathResource("fashion-knowledge-base.json");
            try (InputStreamReader reader = new InputStreamReader(
                    resource.getInputStream(), StandardCharsets.UTF_8)) {
                knowledgeBase = gson.fromJson(reader, FashionKnowledge.class);
                log.info("Fashion knowledge base loaded successfully");
                log.info("Loaded {} color combinations", knowledgeBase.getColorCombinations().size());
                log.info("Loaded {} style rules", knowledgeBase.getStyleRules().size());
            }
        } catch (IOException e) {
            log.error("Error loading fashion knowledge base", e);
            throw new RuntimeException("Failed to load fashion knowledge base", e);
        }
    }

    /**
     * Belirli renkler için uyumlu renkleri önerir
     */
    public List<String> getComplementaryColors(String primaryColor) {
        return knowledgeBase.getColorCombinations().stream()
                .filter(cc -> cc.getPrimaryColor().equalsIgnoreCase(primaryColor))
                .findFirst()
                .map(FashionKnowledge.ColorCombination::getComplementaryColors)
                .orElse(List.of());
    }

    /**
     * Belirli renkler için kaçınılması gereken renkleri döndürür
     */
    public List<String> getColorsToAvoid(String primaryColor) {
        return knowledgeBase.getColorCombinations().stream()
                .filter(cc -> cc.getPrimaryColor().equalsIgnoreCase(primaryColor))
                .findFirst()
                .map(FashionKnowledge.ColorCombination::getAvoidColors)
                .orElse(List.of());
    }

    /**
     * Ortama göre stil önerileri
     */
    public String getOccasionGuideline(String occasion) {
        return knowledgeBase.getOccasionGuidelines().stream()
                .filter(og -> og.getOccasion().equalsIgnoreCase(occasion))
                .findFirst()
                .map(og -> String.format("%s: %s\nÖnerilen Pantolonlar: %s\nÖnerilen Üstler: %s\nRenkler: %s",
                        og.getOccasion(),
                        og.getDescription(),
                        String.join(", ", og.getRecommended().getPants()),
                        String.join(", ", og.getRecommended().getTops()),
                        String.join(", ", og.getRecommended().getColors())))
                .orElse("");
    }

    /**
     * Sezona göre öneriler
     */
    public String getSeasonalRecommendation(String season) {
        return knowledgeBase.getSeasonalRecommendations().stream()
                .filter(sr -> sr.getSeason().equalsIgnoreCase(season))
                .findFirst()
                .map(sr -> String.format("%s Sezonu:\nRenkler: %s\nKumaşlar: %s\nStiller: %s",
                        sr.getSeason(),
                        String.join(", ", sr.getColors()),
                        String.join(", ", sr.getFabrics()),
                        String.join(", ", sr.getStyles())))
                .orElse("");
    }

    /**
     * AI için zenginleştirilmiş context oluşturur
     */
    public String buildEnhancedContext(String userQuery) {
        StringBuilder context = new StringBuilder();
        
        context.append("=== MODA BİLGİ BANKASI ===\n\n");
        
        // Hızlı ipuçları
        context.append("Temel İpuçları:\n");
        knowledgeBase.getQuickTips().forEach(tip -> context.append("• ").append(tip).append("\n"));
        context.append("\n");
        
        // Renk kombinasyonları
        context.append("Renk Uyum Tablosu:\n");
        knowledgeBase.getColorCombinations().forEach(cc -> 
            context.append(String.format("- %s: %s (Uyumlu: %s)\n",
                cc.getPrimaryColor(),
                cc.getDescription(),
                String.join(", ", cc.getComplementaryColors())))
        );
        context.append("\n");
        
        // Stil kuralları
        context.append("Stil Kuralları:\n");
        knowledgeBase.getStyleRules().forEach(sr ->
            context.append(String.format("- %s: %s\n", sr.getRule(), sr.getDescription()))
        );
        context.append("\n");
        
        // Sık yapılan hatalar
        context.append("Kaçınılması Gereken Hatalar:\n");
        knowledgeBase.getCommonMistakes().forEach(cm ->
            context.append(String.format("- %s → Bunun yerine: %s\n", cm.getMistake(), cm.getInstead()))
        );
        
        return context.toString();
    }

    /**
     * Renkleri analiz eder ve öneriler sunar
     */
    public String analyzeColorCombination(List<String> colors) {
        StringBuilder analysis = new StringBuilder();
        analysis.append("Renk Analizi:\n");
        
        for (String color : colors) {
            List<String> complementary = getComplementaryColors(color);
            List<String> avoid = getColorsToAvoid(color);
            
            if (!complementary.isEmpty()) {
                analysis.append(String.format("- %s ile uyumlu: %s\n", 
                    color, String.join(", ", complementary)));
            }
            if (!avoid.isEmpty()) {
                analysis.append(String.format("- %s ile kullanmaktan kaçının: %s\n", 
                    color, String.join(", ", avoid)));
            }
        }
        
        return analysis.toString();
    }

    /**
     * Kumaş uyumunu kontrol eder
     */
    public String checkFabricCompatibility(String fabric1, String fabric2) {
        return knowledgeBase.getFabricCombinations().stream()
                .filter(fc -> (fc.getFabric1().equalsIgnoreCase(fabric1) && fc.getFabric2().equalsIgnoreCase(fabric2)) ||
                             (fc.getFabric1().equalsIgnoreCase(fabric2) && fc.getFabric2().equalsIgnoreCase(fabric1)))
                .findFirst()
                .map(fc -> String.format("%s + %s: %s - %s",
                        fc.getFabric1(), fc.getFabric2(), fc.getCompatibility(), fc.getDescription()))
                .orElse("Bu kumaş kombinasyonu hakkında spesifik bilgi bulunamadı.");
    }

    public FashionKnowledge getKnowledgeBase() {
        return knowledgeBase;
    }
}

