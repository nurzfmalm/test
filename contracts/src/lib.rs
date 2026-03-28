use anchor_lang::prelude::*;

declare_id!("49DzNJHcCXAf8fy9ST5weW7wagudKtszvkuvv2bivfNm");

#[program]
pub mod aegis_protocol {
    use super::*;

    pub fn init_vault(ctx: Context<InitVault>) -> Result<()> {
        let vault = &mut ctx.accounts.vault;
        vault.authority = ctx.accounts.authority.key();
        vault.current_mode = 1;
        vault.paused = false;
        vault.last_switch_ts = Clock::get()?.unix_timestamp;
        vault.target_sol_pct = 50;
        vault.target_usdc_pct = 50;
        vault.pending_rebalance = false;
        Ok(())
    }

    pub fn init_policy(
        ctx: Context<InitPolicy>,
        min_confidence: u8,
        cooldown_secs: i64,
    ) -> Result<()> {
        let policy = &mut ctx.accounts.policy;
        policy.authority = ctx.accounts.authority.key();
        policy.min_confidence = min_confidence;
        policy.cooldown_secs = cooldown_secs;
        Ok(())
    }

    pub fn update_policy(
        ctx: Context<UpdatePolicy>,
        min_confidence: u8,
        cooldown_secs: i64,
    ) -> Result<()> {
        let policy = &mut ctx.accounts.policy;
        require_keys_eq!(policy.authority, ctx.accounts.authority.key(), AegisError::Unauthorized);
        policy.min_confidence = min_confidence;
        policy.cooldown_secs = cooldown_secs;
        Ok(())
    }

    pub fn set_pause(ctx: Context<SetPause>, paused: bool) -> Result<()> {
        let vault = &mut ctx.accounts.vault;
        require_keys_eq!(vault.authority, ctx.accounts.authority.key(), AegisError::Unauthorized);
        vault.paused = paused;
        Ok(())
    }

    pub fn switch_mode(ctx: Context<SwitchMode>, new_mode: u8) -> Result<()> {
        let vault = &mut ctx.accounts.vault;
        let policy = &ctx.accounts.policy;

        require_keys_eq!(vault.authority, ctx.accounts.authority.key(), AegisError::Unauthorized);
        require!(!vault.paused, AegisError::VaultPaused);
        require!(new_mode <= 2, AegisError::InvalidMode);

        let now = Clock::get()?.unix_timestamp;
        let elapsed = now - vault.last_switch_ts;
        require!(elapsed >= policy.cooldown_secs, AegisError::CooldownActive);

        vault.current_mode = new_mode;
        vault.last_switch_ts = now;

        match new_mode {
            0 => {
                vault.target_sol_pct = 70;
                vault.target_usdc_pct = 30;
            }
            1 => {
                vault.target_sol_pct = 50;
                vault.target_usdc_pct = 50;
            }
            2 => {
                vault.target_sol_pct = 30;
                vault.target_usdc_pct = 70;
            }
            _ => return err!(AegisError::InvalidMode),
        }

        vault.pending_rebalance = true;

        Ok(())
    }

    pub fn mark_rebalanced(ctx: Context<MarkRebalanced>) -> Result<()> {
        let vault = &mut ctx.accounts.vault;
        require_keys_eq!(vault.authority, ctx.accounts.authority.key(), AegisError::Unauthorized);
        vault.pending_rebalance = false;
        Ok(())
    }

    pub fn record_decision(
        ctx: Context<RecordDecision>,
        old_mode: u8,
        new_mode: u8,
        confidence: u8,
        verdict: u8,
        risk_score: u8,
    ) -> Result<()> {
        let decision = &mut ctx.accounts.decision;
        decision.authority = ctx.accounts.authority.key();
        decision.old_mode = old_mode;
        decision.new_mode = new_mode;
        decision.confidence = confidence;
        decision.verdict = verdict;
        decision.risk_score = risk_score;
        decision.timestamp = Clock::get()?.unix_timestamp;
        Ok(())
    }
}

#[derive(Accounts)]
pub struct InitVault<'info> {
    #[account(init, payer = authority, space = 8 + VaultState::INIT_SPACE)]
    pub vault: Account<'info, VaultState>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[derive(Accounts)]
pub struct InitPolicy<'info> {
    #[account(init, payer = authority, space = 8 + PolicyConfig::INIT_SPACE)]
    pub policy: Account<'info, PolicyConfig>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[derive(Accounts)]
pub struct UpdatePolicy<'info> {
    #[account(mut)]
    pub policy: Account<'info, PolicyConfig>,
    pub authority: Signer<'info>,
}

#[derive(Accounts)]
pub struct SetPause<'info> {
    #[account(mut)]
    pub vault: Account<'info, VaultState>,
    pub authority: Signer<'info>,
}

#[derive(Accounts)]
pub struct SwitchMode<'info> {
    #[account(mut)]
    pub vault: Account<'info, VaultState>,
    pub policy: Account<'info, PolicyConfig>,
    pub authority: Signer<'info>,
}

#[derive(Accounts)]
pub struct MarkRebalanced<'info> {
    #[account(mut)]
    pub vault: Account<'info, VaultState>,
    pub authority: Signer<'info>,
}

#[derive(Accounts)]
pub struct RecordDecision<'info> {
    #[account(init, payer = authority, space = 8 + DecisionRecord::INIT_SPACE)]
    pub decision: Account<'info, DecisionRecord>,
    #[account(mut)]
    pub authority: Signer<'info>,
    pub system_program: Program<'info, System>,
}

#[account]
#[derive(InitSpace)]
pub struct VaultState {
    pub authority: Pubkey,
    pub current_mode: u8,
    pub paused: bool,
    pub last_switch_ts: i64,
    pub target_sol_pct: u8,
    pub target_usdc_pct: u8,
    pub pending_rebalance: bool,
}

#[account]
#[derive(InitSpace)]
pub struct PolicyConfig {
    pub authority: Pubkey,
    pub min_confidence: u8,
    pub cooldown_secs: i64,
}

#[account]
#[derive(InitSpace)]
pub struct DecisionRecord {
    pub authority: Pubkey,
    pub old_mode: u8,
    pub new_mode: u8,
    pub confidence: u8,
    pub verdict: u8,
    pub risk_score: u8,
    pub timestamp: i64,
}

#[error_code]
pub enum AegisError {
    #[msg("Unauthorized")]
    Unauthorized,
    #[msg("Invalid mode")]
    InvalidMode,
    #[msg("Vault is paused")]
    VaultPaused,
    #[msg("Cooldown still active")]
    CooldownActive,
}
