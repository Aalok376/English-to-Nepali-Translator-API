
"""
Translation module.

Loads the best saved Transformer model and translates English
sentences into Nepali using beam search with repeated phrase filtering.
"""

import torch
import sentencepiece as spm

from config import Config
from transformer import Transformer


def load_model(config):
    model = Transformer(
        source_vocab_size=config.vocab_size,
        target_vocab_size=config.vocab_size,
        pad_id=config.pad_id,
        d_model=config.d_model,
        num_layers=config.num_layers,
        num_heads=config.num_heads,
        d_ff=config.feed_forward_size,
        max_length=config.max_length,
        dropout=config.dropout,
    ).to(config.device)

    checkpoint = torch.load(
        f"{config.checkpoint_dir}/best_model.pt",
        map_location=config.device
    )

    model.load_state_dict(
        checkpoint.get("model_state_dict", checkpoint)
    )

    model.eval()
    return model


def load_tokenizer():
    return spm.SentencePieceProcessor(
        model_file="tokenizer.model"
    )


def block_repeated_tokens(token_scores, target_ids):
    # Prevent repetition of previously generated 3-token sequences.
    if len(target_ids) < 4:
        return token_scores

    last_three = target_ids[-3:]

    for index in range(len(target_ids) - 3):
        if target_ids[index:index + 3] == last_three:
            token_scores[target_ids[index + 3]] = float("-inf")

    return token_scores


def add_final_period(sentence):
    sentence = sentence.strip()

    if sentence and sentence[-1] not in ".?!:;":
        sentence += "."

    return sentence


@torch.no_grad()
def translate_sentence(
    sentence,
    model,
    tokenizer,
    config,
    beam_size=4
):
    source_ids = (
        tokenizer.encode(sentence)[:config.max_length - 1]
        + [config.eos_id]
    )

    source = torch.tensor(
        [source_ids],
        device=config.device
    )

    # Encode the English sentence once.
    encoder_output, source_mask = model.encode(source)

    beams = [(0.0, [config.bos_id])]
    finished = []

    for _ in range(config.max_length - 1):
        count = len(beams)

        targets = torch.tensor(
            [ids for _, ids in beams],
            device=config.device
        )

        # Decode all beams together.
        logits = model.decode(
            targets,
            encoder_output.expand(count, -1, -1),
            source_mask.expand(count, -1, -1, -1),
        )

        log_probs = torch.log_softmax(
            logits[:, -1],
            dim=-1
        )

        candidates = []

        # Generate candidate next tokens for every beam.
        for row, (score, ids) in enumerate(beams):
            token_scores = block_repeated_tokens(
                log_probs[row].clone(),
                ids
            )

            top_scores, top_tokens = token_scores.topk(beam_size)

            for token_score, token in zip(
                top_scores.tolist(),
                top_tokens.tolist()
            ):
                candidates.append(
                    (score + token_score, ids + [token])
                )

        # Select the best candidates.
        candidates.sort(
            key=lambda candidate: candidate[0],
            reverse=True
        )

        beams = []

        for score, ids in candidates:
            if ids[-1] == config.eos_id:
                finished.append(
                    (score / (len(ids) - 1), ids)
                )
            else:
                beams.append((score, ids))

            if len(beams) == beam_size:
                break

        if len(finished) >= beam_size or not beams:
            break

    # Use unfinished beams if no beam generated EOS.
    if not finished:
        finished = [
            (score / (len(ids) - 1), ids)
            for score, ids in beams
        ]

    best_ids = max(
        finished,
        key=lambda item: item[0]
    )[1]

    best_ids = [
        token
        for token in best_ids[1:]
        if token != config.eos_id
    ]

    return tokenizer.decode(best_ids)


def translate_text(sentence, model, tokenizer, config):
    sentence = add_final_period(sentence)

    return translate_sentence(
        sentence,
        model,
        tokenizer,
        config
    )


# Run this file directly for terminal-based translation.
if __name__ == "__main__":

    config = Config()
    tokenizer = load_tokenizer()
    model = load_model(config)

    while True:
        sentence = input("English (or 'quit'): ").strip()

        if sentence.lower() == "quit":
            break

        if not sentence:
            continue

        result = translate_text(
            sentence,
            model,
            tokenizer,
            config
        )

        print("Nepali:", result)
