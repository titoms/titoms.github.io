import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.mdx', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),
    metaTitle: z.string().optional(),
    description: z.string(),
    publishedAt: z.date(),
    updatedAt: z.date().optional(),
    tags: z.array(z.string()),
    imagePrompt: z.string().optional(),
    coverImage: z.string().optional(),
    faqs: z.array(z.object({
      question: z.string(),
      answer: z.string(),
    })).default([]),
    comingSoon: z.boolean().default(false),
    language: z.enum(['en', 'fr', 'es']).default('en'),
    category: z.enum(['ai-agents', 'web-development', 'projects-case-studies', 'training-tutorials']).optional(),
  }),
});

export const collections = { blog };
