package com.example.fashionai.model;

import lombok.Data;
import java.util.List;

@Data
public class FashionKnowledge {
    private List<ColorCombination> colorCombinations;
    private List<StyleRule> styleRules;
    private List<FabricCombination> fabricCombinations;
    private List<SeasonalRecommendation> seasonalRecommendations;
    private List<OccasionGuideline> occasionGuidelines;
    private List<CommonMistake> commonMistakes;
    private List<String> quickTips;

    @Data
    public static class ColorCombination {
        private String id;
        private String primaryColor;
        private List<String> complementaryColors;
        private List<String> avoidColors;
        private String description;
        private List<String> occasion;
    }

    @Data
    public static class StyleRule {
        private String id;
        private String rule;
        private String description;
        private List<String> suitableFor;
        private List<String> bodyTypes;
    }

    @Data
    public static class FabricCombination {
        private String id;
        private String fabric1;
        private String fabric2;
        private String compatibility;
        private String description;
    }

    @Data
    public static class SeasonalRecommendation {
        private String season;
        private List<String> colors;
        private List<String> fabrics;
        private List<String> styles;
    }

    @Data
    public static class OccasionGuideline {
        private String occasion;
        private String description;
        private RecommendedItems recommended;

        @Data
        public static class RecommendedItems {
            private List<String> pants;
            private List<String> tops;
            private List<String> colors;
            private List<String> avoid;
        }
    }

    @Data
    public static class CommonMistake {
        private String mistake;
        private String why;
        private String instead;
    }
}

