# Auditoría offline de assets requeridos por workflows ComfyUI

Workflows leídos: **56**. Se recogen valores de nodos (`widgets_values`/`inputs`), no texto explicativo incrustado en notas.

Referencias exactas: **94** — **43** con nombre presente en modelos activos, **5** solo en Descargas, **46** sin coincidencia exacta.

## Resumen por familia

| Familia | Activos por nombre | Solo en Descargas | Sin coincidencia exacta |
|---|---:|---:|---:|
| `imagen` | 5 | 0 | 9 |
| `video\experimental` | 10 | 5 | 7 |
| `video\hunyuan15` | 4 | 0 | 4 |
| `video\ltx23` | 9 | 0 | 0 |
| `video\ltx25` | 0 | 0 | 6 |
| `video\minimax-h3` | 4 | 0 | 8 |
| `video\text-to-video` | 4 | 0 | 1 |
| `video\wan22` | 15 | 0 | 12 |

Raíces cruzadas: `I:\PESOS\PRISMA_MOTION\ComfyUI\models` y `I:\PESOS\PRISMA_MOTION\DESCARGAS_MODELOS`. Coincidir por nombre no demuestra compatibilidad de arquitectura.

| Archivo requerido | Estado por nombre | Ubicaciones encontradas | Workflows que lo referencian |
|---|---|---|---|
| `ae.safetensors` | Sin coincidencia exacta | — | `imagen\image_z_image_turbo.json` |
| `byt5_small_glyphxl_fp16.safetensors` | Activo | `ACTIVO: text_encoders\byt5_small_glyphxl_fp16.safetensors` | `video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_t2v.json` |
| `clip_l.safetensors` | Sin coincidencia exacta | — | `video\experimental\framepack\framepack_hv_example.json` |
| `clip_vision_h.safetensors` | Activo | `ACTIVO: clip_vision\clip_vision_h.safetensors`<br>`DESCARGAS: SCAIL-2\clip_vision\clip_vision_h.safetensors` | `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json`<br>`video\wan22\video_wan2_2_14B_animate.json` |
| `Cosmos-1_0-Diffusion-7B-Video2World.safetensors` | Activo | `ACTIVO: diffusion_models\Cosmos-1_0-Diffusion-7B-Video2World.safetensors` | `video\experimental\cosmos\image_to_video_cosmos_7B.json` |
| `cosmos_cv8x8x8_1.0.safetensors` | Activo | `ACTIVO: vae\cosmos_cv8x8x8_1.0.safetensors` | `video\experimental\cosmos\image_to_video_cosmos_7B.json` |
| `dw-ll_ucoco_384_bs5.torchscript.pt` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_animate.json` |
| `flux-2-klein-4b.safetensors` | Sin coincidencia exacta | — | `imagen\image_flux2_klein_text_to_image.json` |
| `flux-2-klein-base-4b-fp8.safetensors` | Sin coincidencia exacta | — | `imagen\image_flux2_klein_image_edit_4b_base.json` |
| `flux-2-klein-base-4b.safetensors` | Sin coincidencia exacta | — | `imagen\image_flux2_klein_text_to_image.json` |
| `flux2-vae.safetensors` | Sin coincidencia exacta | — | `imagen\image_flux2_klein_text_to_image.json` |
| `full_encoder_small_decoder.safetensors` | Sin coincidencia exacta | — | `imagen\image_flux2_klein_image_edit_4b_base.json` |
| `gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors` | Activo | `ACTIVO: loras\gemma-3-12b-it-abliterated_lora_rank64_bf16.safetensors` | `video\ltx23\video_ltx2_3_i2v.json`<br>`video\ltx23\video_ltx2_3_ia2v.json`<br>`video\ltx23\video_ltx2_3_ic_lora.json`<br>`video\ltx23\video_ltx2_3_t2v.json` |
| `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | Sin coincidencia exacta | — | `video\ltx25\video_ltx2_5_flf2v.json`<br>`video\ltx25\video_ltx2_5_i2v.json`<br>`video\ltx25\video_ltx2_5_t2v.json` |
| `gemma4_e2b_it_int8_convrot.safetensors` | Sin coincidencia exacta | — | `video\ltx25\video_ltx2_5_flf2v.json`<br>`video\ltx25\video_ltx2_5_i2v.json`<br>`video\ltx25\video_ltx2_5_t2v.json` |
| `gemma_3_12B_it_fp4_mixed.safetensors` | Activo | `ACTIVO: text_encoders\gemma_3_12B_it_fp4_mixed.safetensors` | `video\ltx23\video_ltx2_3_flf2v.json`<br>`video\ltx23\video_ltx2_3_i2v.json`<br>`video\ltx23\video_ltx2_3_ia2v.json`<br>`video\ltx23\video_ltx2_3_ic_lora.json`<br>`video\ltx23\video_ltx2_3_id_lora.json`<br>`video\ltx23\video_ltx2_3_t2v.json` |
| `h3_character_swap_v1.5.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_character_swap.json` |
| `hunyuanvideo1.5_1080p_sr_distilled_fp16.safetensors` | Sin coincidencia exacta | — | `video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_t2v.json` |
| `hunyuanvideo1.5_720p_i2v_fp16.safetensors` | Sin coincidencia exacta | — | `video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json` |
| `hunyuanvideo1.5_720p_t2v_fp16.safetensors` | Sin coincidencia exacta | — | `video\hunyuan15\video_hunyuan_video_1.5_720p_t2v.json` |
| `hunyuanvideo15_latent_upsampler_1080p.safetensors` | Sin coincidencia exacta | — | `video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_t2v.json` |
| `hunyuanvideo15_vae_fp16.safetensors` | Activo | `ACTIVO: vae\hunyuanvideo15_vae_fp16.safetensors` | `video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_t2v.json` |
| `kandinsky5lite_i2v_5s.safetensors` | Sin coincidencia exacta | — | `video\experimental\kandinsky5\kandinsky5_lite_I2V.json` |
| `kandinsky5lite_t2v_sft_5s.safetensors` | En descargas | `DESCARGAS: kandinskylab--Kandinsky-5.0-T2V-Lite-sft-5s\model\kandinsky5lite_t2v_sft_5s.safetensors` | `video\experimental\kandinsky5\kandinsky5_lite_T2V.json` |
| `lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` | Activo | `ACTIVO: loras\lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors`<br>`DESCARGAS: SCAIL-2\loras\lightx2v_I2V_14B_480p_cfg_step_distill_rank64_bf16.safetensors` | `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json`<br>`video\wan22\video_wan2_2_14B_animate.json` |
| `llava_llama3_fp16.safetensors` | Sin coincidencia exacta | — | `video\experimental\framepack\framepack_hv_example.json` |
| `LongCat_distill_lora_rank128_bf16.safetensors` | Sin coincidencia exacta | — | `video\experimental\longcat\LongCatAvatar_audio_image_to_video_example_01.json`<br>`video\experimental\longcat\LongCat_TI2V_example_01.json` |
| `ltx-2.3-22b-dev-fp8.safetensors` | Activo | `ACTIVO: checkpoints\ltx-2.3-22b-dev-fp8.safetensors` | `video\ltx23\video_ltx2_3_i2v.json`<br>`video\ltx23\video_ltx2_3_ia2v.json`<br>`video\ltx23\video_ltx2_3_id_lora.json`<br>`video\ltx23\video_ltx2_3_t2v.json` |
| `ltx-2.3-22b-distilled-fp8.safetensors` | Activo | `ACTIVO: checkpoints\ltx-2.3-22b-distilled-fp8.safetensors` | `video\ltx23\video_ltx2_3_flf2v.json`<br>`video\ltx23\video_ltx2_3_ic_lora.json` |
| `ltx-2.3-22b-ic-lora-union-control-ref0.5.safetensors` | Activo | `ACTIVO: loras\ltx-2.3-22b-ic-lora-union-control-ref0.5.safetensors` | `video\ltx23\video_ltx2_3_ic_lora.json` |
| `ltx-2.3-id-lora-talkvid-3k.safetensors` | Activo | `ACTIVO: loras\ltx-2.3-id-lora-talkvid-3k.safetensors` | `video\ltx23\video_ltx2_3_id_lora.json` |
| `ltx-2.3-spatial-upscaler-x2-1.1.safetensors` | Activo | `ACTIVO: latent_upscale_models\ltx-2.3-spatial-upscaler-x2-1.1.safetensors` | `video\ltx23\video_ltx2_3_i2v.json`<br>`video\ltx23\video_ltx2_3_ia2v.json`<br>`video\ltx23\video_ltx2_3_id_lora.json`<br>`video\ltx23\video_ltx2_3_t2v.json` |
| `ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors` | Sin coincidencia exacta | — | `video\ltx25\video_ltx2_5_flf2v.json`<br>`video\ltx25\video_ltx2_5_i2v.json`<br>`video\ltx25\video_ltx2_5_t2v.json` |
| `ltx-2.5-audio-vae-bf16.safetensors` | Sin coincidencia exacta | — | `video\ltx25\video_ltx2_5_flf2v.json`<br>`video\ltx25\video_ltx2_5_i2v.json`<br>`video\ltx25\video_ltx2_5_t2v.json` |
| `ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors` | Sin coincidencia exacta | — | `video\ltx25\video_ltx2_5_i2v.json`<br>`video\ltx25\video_ltx2_5_t2v.json` |
| `ltx-2.5-video-vae-bf16.safetensors` | Sin coincidencia exacta | — | `video\ltx25\video_ltx2_5_flf2v.json`<br>`video\ltx25\video_ltx2_5_i2v.json`<br>`video\ltx25\video_ltx2_5_t2v.json` |
| `ltx_2.3_22b_distilled_1.1_lora_dynamic_fro09_avg_rank_111_bf16.safetensors` | Activo | `ACTIVO: loras\ltx_2.3_22b_distilled_1.1_lora_dynamic_fro09_avg_rank_111_bf16.safetensors` | `video\ltx23\video_ltx2_3_i2v.json`<br>`video\ltx23\video_ltx2_3_ia2v.json`<br>`video\ltx23\video_ltx2_3_id_lora.json`<br>`video\ltx23\video_ltx2_3_t2v.json` |
| `MelBandRoformer_fp32.safetensors` | Sin coincidencia exacta | — | `video\experimental\longcat\LongCatAvatar_audio_image_to_video_example_01.json` |
| `minimax_h3_audio_vae_fp32.safetensors` | Activo | `ACTIVO: vae\minimax_h3_audio_vae_fp32.safetensors` | `video\minimax-h3\video_minimax_h3_character_swap.json`<br>`video\minimax-h3\video_minimax_h3_fun_controlnet_union.json`<br>`video\minimax-h3\video_minimax_h3_i2v.json`<br>`video\minimax-h3\video_minimax_h3_i2v_continuation.json`<br>`video\minimax-h3\video_minimax_h3_multiframe_reference.json`<br>`video\minimax-h3\video_minimax_h3_r2v.json`<br>`video\minimax-h3\video_minimax_h3_t2v.json`<br>`video\text-to-video\minimax-h3-t2v-windows.json` |
| `minimax_h3_fl2v_turbo_8step_v1.0_comfyui_bf16.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_i2v.json`<br>`video\minimax-h3\video_minimax_h3_i2v_continuation.json`<br>`video\minimax-h3\video_minimax_h3_t2v.json`<br>`video\text-to-video\minimax-h3-t2v-windows.json` |
| `minimax_h3_fl2va_pruned_int8_convrot.safetensors` | Activo | `ACTIVO: diffusion_models\minimax_h3_fl2va_pruned_int8_convrot.safetensors` | `video\minimax-h3\video_minimax_h3_i2v.json`<br>`video\minimax-h3\video_minimax_h3_i2v_continuation.json`<br>`video\minimax-h3\video_minimax_h3_t2v.json`<br>`video\text-to-video\minimax-h3-t2v-windows.json` |
| `minimax_h3_fun_controlnet_union_pruned_int8_convrot.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_fun_controlnet_union.json` |
| `minimax_h3_latent_upscaler_3d_v1_bf16.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_character_swap.json`<br>`video\minimax-h3\video_minimax_h3_i2v.json`<br>`video\minimax-h3\video_minimax_h3_r2v.json`<br>`video\minimax-h3\video_minimax_h3_t2v.json` |
| `minimax_h3_ref2v_turbo_4step_v0.1_comfyui_bf16.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_character_swap.json`<br>`video\minimax-h3\video_minimax_h3_fun_controlnet_union.json`<br>`video\minimax-h3\video_minimax_h3_multiframe_reference.json`<br>`video\minimax-h3\video_minimax_h3_r2v.json` |
| `minimax_h3_ref2va_pruned_int8_convrot.safetensors` | Activo | `ACTIVO: diffusion_models\minimax_h3_ref2va_pruned_int8_convrot.safetensors` | `video\minimax-h3\video_minimax_h3_character_swap.json`<br>`video\minimax-h3\video_minimax_h3_fun_controlnet_union.json`<br>`video\minimax-h3\video_minimax_h3_multiframe_reference.json`<br>`video\minimax-h3\video_minimax_h3_r2v.json` |
| `minimax_h3_video_vae_fp16.safetensors` | Activo | `ACTIVO: vae\minimax_h3_video_vae_fp16.safetensors` | `video\text-to-video\minimax-h3-t2v-windows.json` |
| `minimax_h3_video_vae_int8_convrot.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_character_swap.json`<br>`video\minimax-h3\video_minimax_h3_fun_controlnet_union.json`<br>`video\minimax-h3\video_minimax_h3_i2v.json`<br>`video\minimax-h3\video_minimax_h3_i2v_continuation.json`<br>`video\minimax-h3\video_minimax_h3_multiframe_reference.json`<br>`video\minimax-h3\video_minimax_h3_r2v.json`<br>`video\minimax-h3\video_minimax_h3_t2v.json` |
| `mochi_preview_bf16.safetensors` | Activo | `ACTIVO: diffusion_models\mochi_preview_bf16.safetensors` | `video\experimental\mochi\mochi_text_to_video_example.json` |
| `mochi_vae.safetensors` | Activo | `ACTIVO: vae\mochi_vae.safetensors` | `video\experimental\mochi\mochi_text_to_video_example.json` |
| `moge_2_vitl_normal_fp16.safetensors` | Activo | `ACTIVO: geometry_estimation\moge_2_vitl_normal_fp16.safetensors` | `video\ltx23\video_ltx2_3_ic_lora.json` |
| `oldt5_xxl_fp8_e4m3fn_scaled.safetensors` | Activo | `ACTIVO: text_encoders\oldt5_xxl_fp8_e4m3fn_scaled.safetensors` | `video\experimental\cosmos\image_to_video_cosmos_7B.json` |
| `Qwen-Image-Edit-Lightning-4steps-V1.0-bf16.safetensors` | Sin coincidencia exacta | — | `imagen\image_qwen_image_edit.json` |
| `Qwen-Image-Lightning-8steps-V1.0.safetensors` | Sin coincidencia exacta | — | `imagen\image_qwen_image.json` |
| `qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | Activo | `ACTIVO: text_encoders\qwen3vl_32b_minimax_h3_nvfp4_awq.safetensors` | `video\minimax-h3\video_minimax_h3_character_swap.json`<br>`video\minimax-h3\video_minimax_h3_fun_controlnet_union.json`<br>`video\minimax-h3\video_minimax_h3_i2v.json`<br>`video\minimax-h3\video_minimax_h3_i2v_continuation.json`<br>`video\minimax-h3\video_minimax_h3_multiframe_reference.json`<br>`video\minimax-h3\video_minimax_h3_r2v.json`<br>`video\minimax-h3\video_minimax_h3_t2v.json`<br>`video\text-to-video\minimax-h3-t2v-windows.json` |
| `qwen_2.5_vl_7b_fp8_scaled.safetensors` | Activo | `ACTIVO: text_encoders\qwen_2.5_vl_7b_fp8_scaled.safetensors` | `imagen\image_qwen_image.json`<br>`imagen\image_qwen_image_edit.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_t2v.json` |
| `qwen_3_4b.safetensors` | Sin coincidencia exacta | — | `imagen\image_flux2_klein_image_edit_4b_base.json`<br>`imagen\image_flux2_klein_text_to_image.json`<br>`imagen\image_z_image_turbo.json` |
| `qwen_image_edit_fp8_e4m3fn.safetensors` | Activo | `ACTIVO: diffusion_models\qwen_image_edit_fp8_e4m3fn.safetensors` | `imagen\image_qwen_image_edit.json` |
| `qwen_image_fp8_e4m3fn.safetensors` | Activo | `ACTIVO: diffusion_models\qwen_image_fp8_e4m3fn.safetensors` | `imagen\image_qwen_image.json` |
| `qwen_image_vae.safetensors` | Activo | `ACTIVO: vae\qwen_image_vae.safetensors` | `imagen\image_qwen_image.json`<br>`imagen\image_qwen_image_edit.json` |
| `rt_detr_v4-x-hgnet_fp16.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_fun_controlnet_union.json` |
| `sam2_hiera_base_plus.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_animate.json` |
| `sam3.1_multiplex_fp16.safetensors` | En descargas | `DESCARGAS: SCAIL-2\checkpoints\sam3.1_multiplex_fp16.safetensors` | `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json` |
| `sdpose_wholebody_fp16.safetensors` | Sin coincidencia exacta | — | `video\minimax-h3\video_minimax_h3_fun_controlnet_union.json` |
| `sigclip_vision_patch14_384.safetensors` | Activo | `ACTIVO: clip_vision\sigclip_vision_patch14_384.safetensors` | `video\experimental\framepack\framepack_hv_example.json`<br>`video\hunyuan15\video_hunyuan_video_1.5_720p_i2v.json` |
| `t5xxl_fp16.safetensors` | Activo | `ACTIVO: text_encoders\t5xxl_fp16.safetensors` | `video\experimental\mochi\mochi_text_to_video_example.json` |
| `umt5-xxl-enc-bf16.safetensors` | Sin coincidencia exacta | — | `video\experimental\longcat\LongCatAvatar_audio_image_to_video_example_01.json`<br>`video\experimental\longcat\LongCat_TI2V_example_01.json` |
| `umt5_xxl_fp8_e4m3fn_scaled.safetensors` | Activo | `ACTIVO: text_encoders\umt5_xxl_fp8_e4m3fn_scaled.safetensors`<br>`DESCARGAS: SCAIL-2\text_encoders\umt5_xxl_fp8_e4m3fn_scaled.safetensors` | `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json`<br>`video\wan22\video_wan2_2_14B_animate.json`<br>`video\wan22\video_wan2_2_14B_flf2v.json`<br>`video\wan22\video_wan2_2_14B_fun_camera.json`<br>`video\wan22\video_wan2_2_14B_fun_control.json`<br>`video\wan22\video_wan2_2_14B_fun_inpaint.json`<br>`video\wan22\video_wan2_2_14B_i2v.json`<br>`video\wan22\video_wan2_2_14B_s2v.json`<br>`video\wan22\video_wan2_2_14B_t2v.json`<br>`video\wan22\video_wan2_2_5B_ti2v.json` |
| `wan2.1_14B_SCAIL_2_int8_convrot.safetensors` | En descargas | `DESCARGAS: SCAIL-2\diffusion_models\wan2.1_14B_SCAIL_2_int8_convrot.safetensors` | `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json` |
| `wan2.1_SCAIL_2_DPO_lora_bf16.safetensors` | En descargas | `DESCARGAS: SCAIL-2\loras\wan2.1_SCAIL_2_DPO_lora_bf16.safetensors` | `video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json` |
| `wan2.2_fun_camera_high_noise_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_fun_camera.json` |
| `wan2.2_fun_camera_low_noise_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_fun_camera.json` |
| `wan2.2_fun_control_high_noise_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_fun_control.json` |
| `wan2.2_fun_control_low_noise_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_fun_control.json` |
| `wan2.2_fun_inpaint_high_noise_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_fun_inpaint.json` |
| `wan2.2_fun_inpaint_low_noise_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_fun_inpaint.json` |
| `wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` | Activo | `ACTIVO: diffusion_models\wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` | `video\wan22\video_wan2_2_14B_flf2v.json`<br>`video\wan22\video_wan2_2_14B_i2v.json` |
| `wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors` | Activo | `ACTIVO: loras\wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors` | `video\wan22\video_wan2_2_14B_flf2v.json`<br>`video\wan22\video_wan2_2_14B_fun_camera.json`<br>`video\wan22\video_wan2_2_14B_fun_control.json`<br>`video\wan22\video_wan2_2_14B_fun_inpaint.json`<br>`video\wan22\video_wan2_2_14B_i2v.json` |
| `wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors` | Activo | `ACTIVO: loras\wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors` | `video\wan22\video_wan2_2_14B_flf2v.json`<br>`video\wan22\video_wan2_2_14B_fun_camera.json`<br>`video\wan22\video_wan2_2_14B_fun_control.json`<br>`video\wan22\video_wan2_2_14B_fun_inpaint.json`<br>`video\wan22\video_wan2_2_14B_i2v.json` |
| `wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors` | Activo | `ACTIVO: diffusion_models\wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors` | `video\wan22\video_wan2_2_14B_flf2v.json`<br>`video\wan22\video_wan2_2_14B_i2v.json` |
| `wan2.2_s2v_14B_fp8_scaled.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_s2v.json` |
| `wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors` | Activo | `ACTIVO: diffusion_models\wan2.2_t2v_high_noise_14B_fp8_scaled.safetensors` | `video\wan22\video_wan2_2_14B_t2v.json` |
| `wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors` | Activo | `ACTIVO: loras\wan2.2_t2v_lightx2v_4steps_lora_v1.1_high_noise.safetensors` | `video\wan22\video_wan2_2_14B_s2v.json`<br>`video\wan22\video_wan2_2_14B_t2v.json` |
| `wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors` | Activo | `ACTIVO: loras\wan2.2_t2v_lightx2v_4steps_lora_v1.1_low_noise.safetensors` | `video\wan22\video_wan2_2_14B_t2v.json` |
| `wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors` | Activo | `ACTIVO: diffusion_models\wan2.2_t2v_low_noise_14B_fp8_scaled.safetensors` | `video\wan22\video_wan2_2_14B_t2v.json` |
| `wan2.2_ti2v_5B_fp16.safetensors` | Activo | `ACTIVO: diffusion_models\wan2.2_ti2v_5B_fp16.safetensors` | `video\wan22\video_wan2_2_5B_ti2v.json` |
| `wan2.2_vae.safetensors` | Activo | `ACTIVO: vae\wan2.2_vae.safetensors` | `video\wan22\video_wan2_2_5B_ti2v.json` |
| `Wan2_1_VAE_bf16.safetensors` | En descargas | `DESCARGAS: SCAIL-2\vae\Wan2_1_VAE_bf16.safetensors` | `video\experimental\longcat\LongCatAvatar_audio_image_to_video_example_01.json`<br>`video\experimental\longcat\LongCat_TI2V_example_01.json`<br>`video\experimental\scail2\video_wan21_scail2_character_replacement_int8.json` |
| `Wan2_2-Animate-14B_fp8_e4m3fn_scaled_KJ.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_animate.json` |
| `wan_2.1_vae.safetensors` | Activo | `ACTIVO: vae\wan_2.1_vae.safetensors` | `video\wan22\video_wan2_2_14B_animate.json`<br>`video\wan22\video_wan2_2_14B_flf2v.json`<br>`video\wan22\video_wan2_2_14B_fun_camera.json`<br>`video\wan22\video_wan2_2_14B_fun_control.json`<br>`video\wan22\video_wan2_2_14B_fun_inpaint.json`<br>`video\wan22\video_wan2_2_14B_i2v.json`<br>`video\wan22\video_wan2_2_14B_s2v.json`<br>`video\wan22\video_wan2_2_14B_t2v.json` |
| `WanAnimate_relight_lora_fp16.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_animate.json` |
| `wav2vec2-chinese-base_fp16.safetensors` | Sin coincidencia exacta | — | `video\experimental\longcat\LongCatAvatar_audio_image_to_video_example_01.json` |
| `wav2vec2_large_english_fp16.safetensors` | Sin coincidencia exacta | — | `video\wan22\video_wan2_2_14B_s2v.json` |
| `yolox_l.onnx` | Activo | `ACTIVO: controlnet\yolox_l.onnx`<br>`DESCARGAS: yzd-v--DWPose\yolox_l.onnx` | `video\wan22\video_wan2_2_14B_animate.json` |
| `z_image_turbo_bf16.safetensors` | Activo | `ACTIVO: diffusion_models\z_image_turbo_bf16.safetensors` | `imagen\image_z_image_turbo.json` |
