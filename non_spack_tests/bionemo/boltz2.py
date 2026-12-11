import json

from bionemo_ir.data.schemas import InputRequest, MSARecord, Polymer
from bionemo_ir.pipeline.processor.engine_proc import (
    EngineProcessorConfig,
    build_processor,
)
from bionemo_ir.pipeline.stages.configs import (
    FeatureGeneratorStageConfig,
    WriterStageConfig,
)

SEQUENCE = "ACKIENIKYKGKEVESKLGSQLIDIFNDLDRAKEEYDKLSSPEFIAKFGDWINDEVERNVNEDGEPLLIQDVRQDSSKHYFFILKNGERFDLLTR"

request = InputRequest(
    input_id="T1031",
    polymers=[
        Polymer(
            polymer_type="protein",
            chain_id=["A1"],
            sequence=SEQUENCE,
            msas=[MSARecord(content=f">T1031\n{SEQUENCE}\n")],
        )
    ],
)
rows = [{"record": request, "__record_id": request["input_id"]}]

config = EngineProcessorConfig(
    model_source="boltz-2",
    runtime_args={"num_sampling_steps": 50},
    feature_generator_stage=FeatureGeneratorStageConfig(
        init_context={"random_seed": 42},
    ),
    writer_stage=WriterStageConfig(
        output_path="output/serial",
        format="cif",
    ),
    engine_kwargs={"profile_inference": True},
)

row = build_processor(config)(rows)[0]
scores = json.loads(row["scores"])

summary = {
    "record_id": row["__record_id"],
    "output_path": row["output_path"],
    "model_inference_time_s": round(row["model_inference_time"], 2),
    "score_keys": sorted(scores),
    "ptm": scores["ptm"],
    "mean_plddt": round(sum(scores["plddt"]) / len(scores["plddt"]), 2),
    "pae_shape": [len(scores["pae"]), len(scores["pae"][0])],
}
print(json.dumps(summary, indent=2))
